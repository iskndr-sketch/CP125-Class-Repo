# Lab 03 Exercise 1: Pixel Brightness Checker
def count_bright_spots(pixel_value):
    count = 0
    for i in range(1, len(pixel_value)-1):
        if pixel_value[i] > pixel_value[i-1] and pixel_value[i] > pixel_value[i+1]:
            count += 1
    return count