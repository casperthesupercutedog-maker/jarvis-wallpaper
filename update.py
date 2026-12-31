# Run after changing wallpaper.html: puts the same version inside wallpaper-engine/index.html, for when there is no internet
import base64,pathlib,re
d=pathlib.Path(__file__).resolve().parent; new=(d/'wallpaper.html').read_bytes().replace(b'\r\n',b'\n')
assert new.startswith(b'<!DOCTYPE html>\n<!-- jarvis-wallpaper -->') and new.rstrip().endswith(b'</html>'),'the wallpaper only loads a page with these first two lines and a closing </html>'
f=d/'wallpaper-engine'/'index.html'; s,n=re.subn(r"atob\('[^']*'\)",lambda m:"atob('"+base64.b64encode(new).decode()+"')",f.read_text('utf-8')); assert n==1
f.write_text(s,'utf-8',newline='\n'); print('done')
