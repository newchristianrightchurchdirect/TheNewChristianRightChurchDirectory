import sys,os,shutil
from pypdf import PdfReader,PdfWriter
M='/home/dustin/Websites/church-directory/public/hymnal-media/'
f,k=sys.argv[1],int(sys.argv[2]); src=M+f+'.pdf'
r=PdfReader(src); w=PdfWriter()
for i,p in enumerate(r.pages,1):
    if i!=k: w.add_page(p)
w.write(src+'.tmp'); os.replace(src+'.tmp',src)
# shift later jpgs down
n=len(r.pages)
os.remove(M+f+f'.{k}.jpg')
for j in range(k+1,n+1): os.replace(M+f+f'.{j}.jpg',M+f+f'.{j-1}.jpg')
print('dropped',f,k,'now',n-1,'pages')
