import os
print(os.system('wmic logicaldisk get caption,freespace,size'))