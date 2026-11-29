from PIL import Image,ImageStat

def obstacle(image):
 image=image.convert('RGB');width,height=image.size
 if width<180 or height<80:raise ValueError('Expected a full dinosaur-game canvas')
 background=image.getpixel((width-1,0));dark=sum(background)>384;left=80;right=min(width//2,170);top=max(0,height-75);bottom=height-16
 crop=image.crop((left,top,right,bottom)).convert('L');pixels=list(crop.getdata());count=sum(value<90 if dark else value>170 for value in pixels)
 return count>=8
