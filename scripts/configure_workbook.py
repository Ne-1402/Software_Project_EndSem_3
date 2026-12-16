"""Set saved workbook calculation options without disturbing values, caches or relationships."""
from pathlib import Path
from tempfile import NamedTemporaryFile
import re
from zipfile import ZipFile

file = Path(__file__).resolve().parents[1]/'04_Estimation_and_Schedule.xlsx'
options=b'calcMode="autoNoTable" iterate="1" iterateCount="100" iterateDelta="0.001"'
with NamedTemporaryFile(dir=file.parent, suffix='.xlsx', delete=False) as temp:
    revised = Path(temp.name)
try:
    with ZipFile(file) as source, ZipFile(revised,'w') as dest:
        for info in source.infolist():
            content=source.read(info)
            if info.filename=='xl/workbook.xml':
                end=re.search(rb'</((?:[\w-]+:)?)workbook>',content)
                if end is None:
                    raise ValueError('Cannot find workbook root')
                prefix=end.group(1)
                replacement=b'<'+prefix+b'calcPr '+options+b'/>'
                content,found=re.subn(rb'<(?:[\w-]+:)?calcPr\b[^>]*/>',replacement,content)
                if not found:
                    content=content.replace(end.group(0),replacement+end.group(0))
            dest.writestr(info,content)
    revised.replace(file)
finally:
    revised.unlink(missing_ok=True)
