def rleEncoding(word):
    if not word:
        return;
    count = 1
    result = ""
    for i in range(1,len(word)):
        if(word[i] == word[i - 1]):
            count += 1
        else:
            result += f"{count}{word[i - 1]}"
            count =1;
    result += f"{count}{word[-1]}"
    print(result)
word = input("Enter Word: ");
rleEncoding(word);
