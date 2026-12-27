import datetime
import shutil
import subprocess

mysqldump = shutil.which("mysqldump") or \
    r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysqldump.exe"

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"dump_universite_{ts}.sql"
subprocess.run([
    mysqldump, "-u", "root", "-passia@2007",
    "--routines", "--triggers", "universite",
    "-r", filename
], check=True)
print("Backup saved to", filename)