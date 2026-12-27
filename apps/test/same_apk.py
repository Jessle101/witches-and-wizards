"""Checks that the signed APK in apps/signed holds exactly what was just built: same_apk.py signed.apk unsigned.apk"""
import sys,zipfile
a,b=[{i:z.read(i) for i in z.namelist() if not i.startswith('META-INF/')} for z in map(zipfile.ZipFile,sys.argv[1:3])]
if a!=b:sys.exit('The signed APK is from an older build. Sign the new one: '+', '.join(sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)))[:300])
print('signed APK matches this build')
