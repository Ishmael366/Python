import argparse,json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw

def explore(size=256):
 if not 16<=size<=2048:raise ValueError('Size must be between 16 and 2048')
 y,x=np.mgrid[0:size,0:size];rgb=np.stack([x*255/(size-1),y*255/(size-1),(x+y)*255/(2*(size-1))],axis=-1).round().astype(np.uint8)
 gray=np.rint(rgb@np.array([.2126,.7152,.0722])).astype(np.uint8);red=rgb*np.array([1,0,0],dtype=np.uint8)
 arrays={'Original synthetic field':rgb,'Red channel':red,'Luminance':np.repeat(gray[...,None],3,axis=2),'Inverted':255-rgb,'Rotated':np.rot90(rgb),'Mirror':rgb[:,::-1]};matrix=np.array([[1,2],[3,4]])@np.array([[2,0],[1,2]])
 return arrays,{'shape':list(rgb.shape),'dtype':str(rgb.dtype),'mean_rgb':rgb.mean(axis=(0,1)).tolist(),'matrix_product':matrix.tolist(),'synthetic':True}

def render(arrays,path):
 size=next(iter(arrays.values())).shape[0];sheet=Image.new('RGB',(3*size,2*(size+36)),'#f1f4f7');draw=ImageDraw.Draw(sheet)
 for i,(label,array) in enumerate(arrays.items()):x=(i%3)*size;y=(i//3)*(size+36);sheet.paste(Image.fromarray(array),(x,y));draw.text((x+8,y+size+10),label,fill='#172635')
 sheet.save(path)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',default='output');a=p.parse_args();out=Path(a.output);out.mkdir(exist_ok=True);arrays,report=explore();render(arrays,out/'arrays.png');(out/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
