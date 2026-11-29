from PIL import Image,ImageOps

def palette(image,count=6):
 if type(count) is not int or not 1<=count<=16:raise ValueError('Choose 1 to 16 colours')
 image=ImageOps.exif_transpose(image).convert('RGBA');image.thumbnail((400,400));pixels=[p[:3] for p in image.getdata() if p[3]>0]
 if not pixels:raise ValueError('The image is fully transparent')
 strip=Image.new('RGB',(len(pixels),1));strip.putdata(pixels);quantized=strip.quantize(colors=count,method=Image.Quantize.MEDIANCUT);colours=quantized.getpalette();result=[]
 for total,index in sorted(quantized.getcolors(),reverse=True):
  rgb=tuple(colours[index*3:index*3+3]);result.append({'hex':'#'+''.join(f'{x:02x}' for x in rgb),'rgb':rgb,'percent':round(total/len(pixels)*100,2)})
 return result
