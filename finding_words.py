letter =input("select the sentence: ",) #the line u want to search in
word   =input("select the wordd u want to search: ",) #the word you want to search for

find=letter.find(word)  #code to find the word
print("the word is placed at ",find)

# below is the code for finding the no. of occurrences of it
count=letter.count(word) 
print("the number of same words is ",count)
