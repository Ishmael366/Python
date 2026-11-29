from PIL import Image,ImageDraw,ImageFont,ImageOps

def watermark(image,text,opacity=160,position='bottom-right'):
 if not text.strip():raise ValueError('Add watermark text')
 if not 0<=opacity<=255:raise ValueError('Opacity must be 0 to 255')
 if position not in ('bottom-right','bottom-left','top-right','top-left'):raise ValueError('Unknown position')
 image=ImageOps.exif_transpose(image).convert('RGBA');layer=Image.new('RGBA',image.size);draw=ImageDraw.Draw(layer);font=ImageFont.load_default(size=max(12,min(image.size)//22));box=draw.textbbox((0,0),text,font=font);w,h=box[2]-box[0],box[3]-box[1];pad=max(8,min(image.size)//40)
 if w+2*pad>image.width or h+2*pad>image.height:raise ValueError('Text does not fit this image; shorten it or use a larger image')
 x=image.width-w-pad if position.endswith('right') else pad;y=image.height-h-pad if position.startswith('bottom') else pad
 draw.text((x,y-box[1]),text,font=font,fill=(255,255,255,opacity),stroke_width=1,stroke_fill=(0,0,0,opacity));return Image.alpha_composite(image,layer)
