import os
import shutil


original_dir = 'IndianFoods_Classification'
food_dirs = os.listdir(original_dir)

test_path = os.path.join(original_dir,'test')
train_path = os.path.join(original_dir, 'train')
validation_path = os.path.join(original_dir, 'validation')

for food in food_dirs:
  test_path_food = os.path.join(test_path, food)
  train_path_food = os.path.join(train_path, food)
  validation_path_food = os.path.join(validation_path, food)

  if not os.path.exists(test_path_food):
    os.makedirs(test_path_food)
  if not os.path.exists(train_path_food):
    os.makedirs(train_path_food)
  if not os.path.exists(validation_path_food):
    os.makedirs(validation_path_food)

  food_images = os.listdir(os.path.join(original_dir, food))
  
  for image in food_images[0:5]:
    src_path = original_dir+'/'+food
    src = os.path.join(src_path, image)
    dest = os.path.join(test_path_food,image)
    shutil.copyfile(src, dest)
  for image in food_images[5:10]:
    src_path = original_dir+'/'+food
    src = os.path.join(src_path, image)
    dest = os.path.join(validation_path_food,image)
    shutil.copyfile(src, dest)   
  for image in food_images[10:]:
    src_path = original_dir+'/'+food
    src = os.path.join(src_path, image)
    dest = os.path.join(train_path_food,image)
    shutil.copyfile(src, dest)


