"""OCR the FULL (media box) page of every cropped hymn PDF page. out: cropscan/<pre>/<N>.<k>.json
{media:[..], crop:[..], rows:[[y_top_pts, y_bot_pts, x0_frac, text],...]} y measured from page TOP in pts"""
import json,os,sys,subprocess,re,glob
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
from multiprocessing import get_context
MED='/home/dustin/Websites/church-directory/public/hymnal-media/'
def boxes(pdf,k):
    o=subprocess.run(['pdfinfo','-box','-f',str(k),'-l',str(k),pdf],capture_output=True,text=True).stdout
    g=lambda n: [float(x) for x in re.search(n+r':\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)',o).groups()]
    return g(r'Page\s+\d+\s+MediaBox') if re.search(r'Page\s+\d+\s+MediaBox',o) else g('MediaBox'), g(r'Page\s+\d+\s+CropBox') if re.search(r'Page\s+\d+\s+CropBox',o) else g('CropBox')
def init():
    global E,cv2
    import cv2; cv2.setNumThreads(1)
    from rapidocr_onnxruntime import RapidOCR; E=RapidOCR(intra_op_num_threads=1,inter_op_num_threads=1)
def one(a):
    pdf,k,out=a
    try:
        m,c=boxes(pdf,k)
        tmp=f'/tmp/claude-1000/s/673685118975/scratchpad/cs/{os.getpid()}'
        subprocess.run(['pdftoppm','-f',str(k),'-l',str(k),'-r','150','-gray','-singlefile',pdf,tmp],check=True)
        im=cv2.imread(tmp+'.pgm'); H,Wd=im.shape[:2]; sc=(m[3]-m[1])/H
        res,_=E(im); rows=[]
        for b,t,s in (res or []):
            ys=[p[1] for p in b]; xs=[p[0] for p in b]
            rows.append([round(min(ys)*sc,1),round(max(ys)*sc,1),round(min(xs)/Wd,3),t])
        rows.sort()
        json.dump({'media':m,'crop':c,'rows':rows},open(out,'w'),ensure_ascii=False); return 1
    except Exception as e: print('ERR',pdf,k,e,flush=True); return 0
if __name__=='__main__':
    os.makedirs('/tmp/claude-1000/s/673685118975/scratchpad/cs',exist_ok=True)
    jobs=[]
    for pre in sys.argv[2:]:
        os.makedirs(f'cropscan/{pre}',exist_ok=True)
        for pdf in sorted(glob.glob(MED+pre+'/*.pdf')):
            n=os.path.basename(pdf)[:-4]
            pg=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
            for k in range(1,pg+1):
                m,c=boxes(pdf,k)
                if [round(x) for x in m]!=[round(x) for x in c]:
                    out=f'cropscan/{pre}/{n}.{k}.json'
                    if not os.path.exists(out): jobs.append((pdf,k,out))
    print('jobs',len(jobs),flush=True)
    with get_context('spawn').Pool(int(sys.argv[1]),initializer=init) as P:
        print('done',sum(P.imap_unordered(one,jobs,chunksize=4)),flush=True)
