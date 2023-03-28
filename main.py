from email.mime import image

from PIL import Image, ImageEnhance
import random

# holds the names of generated images to verify if they are not duplicated
nameCheck_list = []

# lists for images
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

temp_image_plac_holder = []
temp_image_plac_holder2 = []
temp_image_plac_holder_3 = []
temp_image_plac_holder_4 = []

image_rand_list = []
image_rand_list2 = []
image_rand_list3 = []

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
# index reset to make sure the loop index does not go out of bound
index_reset = 0

# saving name as a number called indexsave, this is to make sure that the images name do not get replaced by an image because of the similarity of thier names
index_save = 0

# loop count method to determine which is grater the background or the character layers
counter = 0  # counterLayer to store and decide how many times the main loop is going to loop
counter_2 = 0  # counterLayer to store and decide how many times the main loop is going to loop

if counterLayer1 > counterLayer2:
    counter = counterLayer1
else:
    counter = counterLayer2

main_index = 0
print("Images generating!!!")
# main for loop for the background loop that will/ might determine the number of generated NFT's
for i in range(900):

    layerIndex1_random = random.randrange(0, counterLayer1)
    if layerIndex1_random in image_rand_list:
        layerIndex1_random = random.randrange(0, counterLayer1)
    image_rand_list.append(layerIndex1_random)

    image_Layer_1 = Image.open(r"" + imageLayer_1[layerIndex1_random]).convert("RGBA")

    layerIndex1_random = random.randrange(0, counterLayer2)
    if layerIndex1_random in image_rand_list2:
        layerIndex1_random = random.randrange(0, counterLayer2)
    image_rand_list2.append(layerIndex1_random)

    image_Layer_2 = Image.open(r"" + imageLayer_2[layerIndex1_random]).convert("RGBA")

    image_Layer_5 = Image.open(r"" + imageLayer_5[0]).convert("RGBA")

    Layer1 = Image.new("RGBA", image_Layer_1.size, (0, 0, 0, 0))

    Layer1.paste(image_Layer_1, (0, 0))
    Layer1_result = Image.alpha_composite(Layer1, image_Layer_2)

    temp_image_plac_holder.append(Layer1_result)

    index_save += 1
    index_reset += 1
    layerIndex1 += 1
    # saving the image into the file
    # Layer1_result.save("./image_results/" + str(index_save) + ".png")
    # Layer1_result.show()

    if layerIndex1 == counterLayer1:
        layerIndex1 = random.randrange(0, counterLayer1)

    if counterLayer2 == layerIndex2:
        index_reset = 0

    if counterLayer2 > counter:
        counter = counterLayer2
    else:
        counter_2 = index_save

# getting the range of the generated
temp_range = len(temp_image_plac_holder)
index_save = 0
back = []

for p in range(200):
    temp_random = random.randrange(0, temp_range)
    if temp_random in back:
        temp_random = random.randrange(0, temp_range)
    back.append(temp_random)
    Layer5_result = Image.alpha_composite(temp_image_plac_holder[temp_random], image_Layer_5)
    temp_image_plac_holder_3.append(Layer5_result)

for x in range(200):
    layerIndex1_random = random.randrange(0, counterLayer2)
    if layerIndex1_random in image_rand_list3:
        layerIndex1_random = random.randrange(0, counterLayer2)
    image_rand_list3.append(layerIndex1_random)

    imageLayer3 = Image.open(r"" + imageLayer_3[layerIndex1_random]).convert("RGBA")

    Layer2 = Image.new("RGBA", imageLayer3.size, (0, 0, 0, 0))
    Layer2.paste(imageLayer3, (0, 0))

    Layer2_result = Image.alpha_composite(temp_image_plac_holder[layerIndex3], Layer2)
    Layer5_result_final = Image.alpha_composite(temp_image_plac_holder_3[layerIndex3], Layer2)

    index_save += 1
    index_reset += 1
    layerIndex3 += 1

    Layer2_result.save("./image_results/" + str(index_save) + str(0) + ".png")
    Layer5_result_final.save("./image_results/" + str(0) + str(0) + str(index_save) + ".png")
    # Layer2_result.show()
    temp_image_plac_holder2.append(Layer2_result)
    temp_image_plac_holder_4.append(Layer5_result_final)

    if layerIndex3 == temp_range:
        layerIndex3 = 0

    if index_reset == counterLayer3:
        index_reset = 0

temp_random = round(len(temp_image_plac_holder2))

index_save = len(temp_image_plac_holder2)
getTempRandom = []

for x in range(200):
    layerIndex4 = random.randrange(0, temp_random)
    if layerIndex4 in getTempRandom:
        layerIndex4 = random.randrange(0, temp_random)
    getTempRandom.append(layerIndex4)

    imageLayer4 = Image.open(r"" + imageLayer_4[0]).convert("RGBA")

    layer4 = Image.new("RGBA", imageLayer4.size, (0, 0, 0, 0))
    layer4.paste(imageLayer4, (0, 0))

    Layer4_result = Image.alpha_composite(temp_image_plac_holder2[layerIndex4], layer4)
    Layer5_result = Image.alpha_composite(temp_image_plac_holder_4[layerIndex4], layer4)

    index_save += 1
    Layer4_result.save("./image_results/" + str(index_save) + ".png")
    Layer5_result.save("./image_results/" + str(0) + str(index_save) + ".png")

main_index += 1

print("Images generated. completed!!!")