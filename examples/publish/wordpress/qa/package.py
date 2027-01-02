"""Build two deterministic distributions from one plugin source tree."""
from pathlib import Path
import hashlib
import stat
import zipfile

root = Path(__file__).resolve().parents[1]
source = root / 'package/taza-index-charts'
target = root / 'qa/runtime/mount'
target.mkdir(exist_ok=True, parents=True)
names = ['COPYING', 'readme.txt', 'settings.php', 'taza-index-charts.php', 'uninstall.php']
private = b' * Update URI: https://taza.ae/research/press/sources/index-embeds.html\n'
sums = []
for standalone in (True, False):
    out = root / ('taza-index-charts.zip' if standalone else 'taza-index-charts-wordpress-org.zip')
    with zipfile.ZipFile(out, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in names:
            file = source / name
            assert file.is_file() and not file.is_symlink()
            data = file.read_bytes()
            if standalone and name == 'taza-index-charts.php':
                key = b' * Text Domain: taza-index-charts\n'
                assert data.count(key) == 1 and b'Update URI:' not in data
                data = data.replace(key,key + private)
            if standalone and name == 'readme.txt':
                data = data.replace(b'Clear cached pages.',b'Clear cached pages. Updates to this directly installed ZIP are manual.')
            info = zipfile.ZipInfo('taza-index-charts/' + name, (2027,1,2,0,0,0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(info, data)
    with zipfile.ZipFile(out) as archive:
        assert not archive.testzip() and len(archive.namelist()) == 5
    sums.append(hashlib.sha256(out.read_bytes()).hexdigest()+'  '+out.name)
    (target / out.name).write_bytes(out.read_bytes())
(root / 'SHA256SUMS').write_text('\n'.join(sums)+'\n')
print('\n'.join(sums))
