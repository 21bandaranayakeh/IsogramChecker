a = ''
count2 = 0


a = str(input('Please enter a string.'))
dict1 = {

}
for i in a:
    try:
        dict1[i] += 1
        count2 = 1
    except:
        dict1[i] = 1


if count2 != 0:
    print('Your string is not an isogram.')
else:
    print('Your string is an isogram.')

