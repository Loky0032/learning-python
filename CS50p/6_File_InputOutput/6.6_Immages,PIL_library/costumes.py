import sys

from PIL import immage


images = []                     #accuumulate images in a list

for arg in sys.argv[1:]:                #loop through command line arguments
    image = Image.open(arg)                #import image from file
    images.append(image)                        #import image to list


images[0].save( 
    "costumes.gif" , save_all = True , append_images = [images[1]] , duration = 200 , loop = 0              #indicate to save all images in the list to a single gif file and set the duration of each frame and loop count
)


