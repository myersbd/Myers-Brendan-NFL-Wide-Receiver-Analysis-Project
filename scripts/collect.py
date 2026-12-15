"""Download and cache the unmodified nflverse 2024 player-statistics CSV."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import io
import json
import time
from urllib.parse import urljoin, urlsplit
import requests

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'https://github.com/nflverse/nflverse-data/releases/download/player_stats/player_stats_2024.csv'
RELEASE = 'https://api.github.com/repos/nflverse/nflverse-data/releases/tags/player_stats'
ASSET = 'player_stats_2024.csv'
USER_AGENT = 'BrendanMyers-ClassResearch/1.0 (+https://github.com/myersbd/Myers-Brendan-NFL-Wide-Receiver-Analysis-Project)'
METADATA = ROOT / 'data/collection_metadata.json'


def collect():
    # Reuse the exact cached bytes on subsequent runs instead of downloading again.
    if METADATA.exists():
        metadata = json.loads(METADATA.read_text())
        raw_path = ROOT / metadata['raw_path']
        if raw_path.exists():
            if hashlib.sha256(raw_path.read_bytes()).hexdigest() != metadata['sha256']:
                raise ValueError('Cached raw file differs from its checksum; inspect it before continuing.')
            print(f"Using cached raw file: {metadata['raw_path']}")
            return metadata
    session = requests.Session()
    session.headers.update({'User-Agent': USER_AGENT})
    last_request = None

    def request(url, accept):
        nonlocal last_request
        if last_request is not None:
            time.sleep(max(0, 2.0 - (time.monotonic() - last_request)))
        response = session.get(url, headers={'Accept': accept}, timeout=(15, 120), allow_redirects=False)
        last_request = time.monotonic()
        if response.status_code in (403, 429):
            raise RuntimeError(f'Access limited ({response.status_code}). Stop. Retry-After: '
                               f'{response.headers.get("Retry-After", "not supplied")}')
        return response

    robots_status = {}

    def get(url, accept):
        for _ in range(6):
            parts = urlsplit(url)
            if parts.scheme != 'https' or parts.netloc not in {
                'api.github.com', 'release-assets.githubusercontent.com'
            }:
                raise RuntimeError('Unexpected download host. Review the release manually.')
            robots_url = urljoin(url, '/robots.txt')
            if robots_url not in robots_status:
                rules = request(robots_url, 'text/plain')
                robots_status[robots_url] = rules.status_code
                # Neither host published a robots file on the verification date.
                # Stop for human review if a policy appears or the check fails.
                if rules.status_code != 404:
                    raise RuntimeError(f'Review {robots_url} (HTTP {rules.status_code}) before collecting.')
            response = request(url, accept)
            if response.status_code in (301, 302, 303, 307, 308):
                url = urljoin(url, response.headers['Location'])
                continue
            if response.status_code != 200:
                raise RuntimeError(f'Unexpected HTTP {response.status_code} from {parts.netloc}')
            return response
        raise RuntimeError('Too many redirects')

    release = get(RELEASE, 'application/vnd.github+json').json()
    assets = [a for a in release['assets'] if a['name'] == ASSET]
    if len(assets) != 1:
        raise ValueError('Expected one 2024 CSV in the player_stats release')
    response = get(assets[0]['url'], 'application/octet-stream')
    payload = response.content
    reader = csv.DictReader(io.StringIO(payload.decode('utf-8-sig')))
    required = {'player_id', 'season', 'season_type', 'week', 'position', 'targets', 'fantasy_points_ppr'}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError('Downloaded file does not have the expected CSV fields')
    raw_records = sum(1 for _ in reader)
    if not raw_records:
        raise ValueError('Downloaded CSV is empty')
    collected = datetime.now(timezone.utc)
    relative = f'data/raw/player_stats_2024_{collected:%Y-%m-%d}.csv'
    raw_path = ROOT / relative
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    raw_path.write_bytes(payload)
    metadata = {
        'source_url': SOURCE, 'collected_at_utc': collected.isoformat(),
        'http_status': response.status_code, 'user_agent': USER_AGENT,
        'pause_seconds': 2, 'raw_path': relative, 'raw_records': raw_records,
        'raw_bytes': len(payload), 'raw_columns': len(reader.fieldnames),
        'sha256': hashlib.sha256(payload).hexdigest(),
        'release_api': RELEASE, 'asset_api': assets[0]['url'],
        'robots_checks': robots_status,
        'license_url': 'https://github.com/nflverse/nflverse-data/blob/main/LICENSE.md'
    }
    METADATA.write_text(json.dumps(metadata, indent=2) + '\n')
    print(json.dumps(metadata, indent=2))
    return metadata


if __name__ == '__main__':
    collect()
