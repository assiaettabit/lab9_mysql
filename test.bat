@echo off
set MYSQL="C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"
echo === Test CLI ===
python cli.py add-course "Cours Test"
python cli.py list-courses
echo === Sauvegarde ===
python backup.py
for /f %%f in ('dir /b /o:n dump_universite_*.sql') do set DUMP=%%f
echo === Restauration dans universite_test ===
%MYSQL% -u root -p universite_test < %DUMP%
%MYSQL% -u root -p -e "SELECT * FROM universite_test.cours;"