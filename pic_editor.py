from PIL import Image

image = Image.open('monro.jpg')
red, green, blue = image.split()

left_crop_cords = (100, 0, image.width, image.height)
middle_crop_cords = (50, 0, image.width - 50, image.height)
right_crop_cords = (0, 0, image.width - 100, image.height)

red_left = red.crop(left_crop_cords)
red_middle = red.crop(middle_crop_cords)

blue_middle = blue.crop(middle_crop_cords)
blue_right = blue.crop(right_crop_cords)

cropped_green = green.crop(middle_crop_cords)

blended_red = Image.blend(red_left, red_middle, 0.5)
blended_blue = Image.blend(blue_middle, blue_right, 0.5)

edited_image = Image.merge('RGB', (blended_red, cropped_green, blended_blue))
edited_image.save('edited_image.jpg')
edited_image.thumbnail((80, 80))
edited_image.save('edited_image_ava.jpg')