from PIL import Image
import random

# image input lists
imageLayer_1 = ["images/Orange.png", "images/Pastel-Green.png", "images/Pink.png", "images/Purple.png",
                "images/Red.png", "images/Royal-Blue.png", "images/Sky-Blue.png", "images/Yellow.png"]
imageLayer_2 = ["images/L2.png", "images/L3.png", "images/L4.png", "images/L5.png", "images/L6.png", "images/L15.png",
                "images/L16.png", "images/L17.png", "images/L18.png", "images/L19.png", "images/L20.png",
                "images/L21.png"]
imageLayer_3 = ["images/C1.png", "images/C2.png", "images/C3.png", "images/C4.png", "images/C5.png", "images/C6.png",
                "images/C7.png", "images/C8.png", "images/C9.png", "images/C10.png", "images/C11.png", "images/C12.png",
                "images/C13.png", "images/C14.png", "images/C15.png", "images/C16.png", "images/C17.png",
                "images/C18.png", "images/C19.png", "images/C20.png", "images/C21.png", "images/C22.png",
                "images/C23.png", "images/C24.png", "images/C25.png", "images/C26.png", "images/C27.png",
                "images/C28.png", "images/C29.png", "images/C30.png", "images/C31.png", "images/C32.png",
                "images/C33.png", "images/C34.png", "images/C35.png", "images/C36.png"]
imageLayer_4 = ["images/Patch.png"]
imageLayer_5 = ["./images/Sword.png"]

# temporary images placeholder
temp_image_plac_holder = []
global total_temp_image_plac_holder
temp_image_plac_holder2 = []
global total_temp_image_plac_holder2
temp_image_plac_holder_3 = []
total_temp_image_plac_holder3 = len(temp_image_plac_holder_3)
temp_image_plac_holder_4 = []
total_temp_image_plac_holder4 = len(temp_image_plac_holder_4)

# 2D loop to store the generated numbers in the array image_rand_list
image_rand_list = []

# getting the size/ range of the image layer list
counterLayer1 = len(imageLayer_1)
counterLayer2 = len(imageLayer_2)
counterLayer3 = len(imageLayer_3)
counterLayer4 = len(imageLayer_4)
counterLayer5 = len(imageLayer_5)

# index's for the looping through the lists
layerIndex1 = 0
layerIndex2 = 0
layerIndex3 = 0
layerIndex4 = 0
layerIndex5 = 0

# declaring variables for the amount of times the loop will loop
main_loop = 900
subMain_loop = 200

# random number generator declaration
layerIndex1_random = 0


# random loop generator
def random_loop(Layer_Counter):
    layerIndex1_random = random.randrange(0, Layer_Counter)
    if layerIndex1_random in image_rand_list:
        layerIndex1_random = random.randrange(0, Layer_Counter)
    image_rand_list.append(layerIndex1_random)

    return layerIndex1_random
global save_index
global save_index_
def main(backlayerImage,image_list2,MainLoop, layerCounter1,layerCounter2):

    for layer in range(MainLoop):
        image_Layer_1 = Image.open(r"" + backlayerImage[random_loop(layerCounter1)]).convert("RGBA")
        image_Layer_2 = Image.open(r"" + image_list2[random_loop(layerCounter2)]).convert("RGBA")

        Layer = Image.new("RGBA", image_Layer_1.size, (0, 0, 0, 0))
        Layer.paste(image_Layer_1, (0, 0))

        results1 = Image.alpha_composite(image_Layer_1, image_Layer_2)
        #results1.show()

        temp_image_plac_holder.append(results1)
    total_temp_image_plac_holder = len(temp_image_plac_holder)
    subMain(imageLayer_3, temp_image_plac_holder, subMain_loop, counterLayer2, total_temp_image_plac_holder)


def subMain(backlayerImage,image_list2,subMain_loop, layerCounter1,layerCounter2):
    save_inde_2 =0
    save_index = 0
    for i in range(subMain_loop):
        imageLayer = Image.open(r"" + backlayerImage[random_loop(layerCounter1)]).convert("RGBA")

        Layer = Image.new("RGBA", imageLayer.size, (0, 0, 0, 0))
        Layer.paste(imageLayer, (0, 0))
        save_index += 1
        results = Image.alpha_composite(image_list2[random_loop(layerCounter2)], Layer)
        #results.show()
        results.save("./image_results/" + str(save_index) + ".png")
        temp_image_plac_holder2.append(results)

    total_temp_image_plac_holder2 = len(temp_image_plac_holder2)
    subLayer(imageLayer_4,temp_image_plac_holder2, subMain_loop, total_temp_image_plac_holder2, counterLayer4,total_temp_image_plac_holder2)

def subLayer(frontlayerImage,image_list2,subMain_loop, layerCounter1,layerCounter2, save_index):

    save_index_ = save_index
    for i in range(subMain_loop):
        imageLayer = Image.open(r"" + frontlayerImage[random_loop(layerCounter2)]).convert("RGBA")

        Layer = Image.new("RGBA", imageLayer.size, (0, 0, 0, 0))
        Layer.paste(imageLayer, (0, 0))
        save_index_ +=1
        results = Image.alpha_composite(image_list2[random_loop(layerCounter1)], Layer)
        #results.show()
        results.save("./image_results/" + str(save_index_) + ".png")
        temp_image_plac_holder2.append(results)

main(imageLayer_1, imageLayer_2, main_loop, counterLayer1, counterLayer2)

