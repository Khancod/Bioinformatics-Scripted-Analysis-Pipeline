import os
import gzip
import shutil
import urllib.request
import csv
import pandas as pd
import subprocess
import sys

try:
    from Bio.Blast import NCBIWWW
    from Bio.Blast import NCBIXML
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "biopython"])
    from Bio.Blast import NCBIWWW
    from Bio.Blast import NCBIXML

print('Pipeline script executing...')
