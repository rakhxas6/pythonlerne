file = open('youtube.text', 'w')

try:
    file.write('Hello, YouTube!')
finally:
    file.close()



with open('youtube.txt', 'w') as file:
    file.write('chai aur python')
