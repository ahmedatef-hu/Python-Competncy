def rleDecoding(word):
    if not word:
        return;
    count = ''
    result = ''
    for char in word:
        if char.isdigit():
            count += char
        else:
            result += char * int(count)
            count =''
    print(result)

rleDecoding(input("Enter Encoding data: "))
