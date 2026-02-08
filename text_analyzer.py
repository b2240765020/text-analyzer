import locale


from sys import argv

locale.setlocale(locale.LC_ALL, "en_US")


def statistics_of_text():
    f_in = open(argv[1])
    text="".join(f_in.readlines())
    end_of_sen=["!","?"]
    count=0      # count refers to  number of sentences
    for i in range(len(text)):
        if text[i] in end_of_sen:
            count+=1        # checking the lines which ends with "!" and "?"
        if text[i]==".":
            if i+2<len(text) and text[i+1]=="." and text[i+2]==".": # checking if it is "..."
                count-=1       # for counting three dots like one character
            else:
                count+=1

    clean_words=[word.strip('!()[]{};:"\,<>./?@#$%^&*_~') for word in text.split()]   #removing punctuations from text except "'" and "-"
    punctuations=["'","-"]
    count_characters=0
    for word in clean_words:
        if word[len(word)-1] in punctuations:   #removing punctuations that are not between alphanumerical characters
            count_characters+=len(word)-1
        else:
            count_characters+=len(word)    #count_characters refers to characters(just words)


    num_characters=len(text)
    num_words=len(text.split())
    f_out= open(argv[2], "w")
    f_out.write("Statistics about {:7}:\n".format(argv[1]))
    f_out.write("{:24}: {}\n".format("#Words",num_words))
    f_out.write("{:24}: {}\n".format("#Sentences",count))
    f_out.write("{:24}: {:.2f}\n".format("#Words/#Sentences",num_words/count))
    f_out.write("{:24}: {}\n".format("#Characters",num_characters))
    f_out.write("{:24}: {}\n".format("#Characters (Just Words)",count_characters))





def frequencies_of_words():
    f_in= open(argv[1])
    text = "".join(f_in.readlines())
    num_words=len(text.split())
    text = text.lower()
    clean_words = [word.strip('!()[]{};:"\,<>./?@#$%^&*_~') for word in text.split()]
    punctuations = ["'", "-"]
    # for removing punctuations that are not between alphanumerical characters and adding the new version off the word to the word list
    for word in clean_words:
        if word[len(word)-1] in punctuations:
            new_word = word.strip("'-")
            clean_words.remove(word)
            clean_words.append(new_word)



    frequencies = {}     # dictionary that shows the counts of words
    for item in clean_words:
        if item in frequencies:
            frequencies[item]+=1
        else:
            frequencies[item]=1
    word_frequencies={word: count/num_words for word,count in frequencies.items()}
    # dictionary that shows frequencies of words


    result_for_short=100    #assuming that there can't be a word longer than 100 characters
    for word in word_frequencies.keys():
        result_for_short=min(result_for_short,len(word))      #shortest word's length

    shortest_count=0
    for word in word_frequencies.keys():
        if len(word)==result_for_short:
            shortest_count+=1
    if shortest_count==1:     #only one shortest word
        for word in word_frequencies.keys():
            if len(word)==result_for_short:
                freq_shortest_word=word_frequencies[word] # finding frequency of the shortest word
                shortest_word=word
                f_out = open(argv[2], "a")
                f_out.write("{:24}: {:24} ({:.4f})\n".format("The Shortest Word",shortest_word,freq_shortest_word))

    # if there is more than one word with the same length
    else:
        f_out = open(argv[2], "a")
        f_out.write("{:24}:\n".format("The Shortest Words"))
        shortest_words = {}      # adding the shortest words and frequencies
        for word in word_frequencies.keys():
            if len(word)==result_for_short:
                shortest_words[word] = word_frequencies[word]
        sorted_shortest_words=dict(sorted(shortest_words.items(), key=lambda i:(-i[1], i[0])))
        # sorting the dictionary first according to their frequencies in descending order and using increasing alphabetical order as a tie-breaker
        for a in sorted_shortest_words.keys():
                f_out.write("{:24} ({:.4f})\n".format(a,sorted_shortest_words[a]))



    result_for_long=0
    for word in word_frequencies.keys():
        result_for_long=max(result_for_long,len(word))    #longest word's length
    longest_count=0
    for word in clean_words:
        if len(word)==result_for_long:
            longest_count+=1    #calculating how many longest word are there
    if longest_count==1:
        for word in clean_words:
            if len(word)==result_for_long:
                longest_word = word
                f_out = open(argv[2], "a")
                f_out.write("{:24}: {:24} ({:.4f})\n".format("The Longest Word",longest_word,word_frequencies[longest_word]))

    else:
        f_out = open(argv[2], "a")
        f_out.write("{:24}:\n".format("The Longest Words"))
        longest_words = {}       #adding the longest words and frequencies
        for word in word_frequencies.keys():
            if len(word)==result_for_long:
                longest_words[word]=word_frequencies[word]
        sorted_longest_words=dict(sorted(longest_words.items(), key=lambda i:(-i[1], i[0])))
        for a in sorted_longest_words.keys():
            f_out.write("{:24} ({:.4f})\n".format(a, sorted_longest_words[a]))



    sorted_word_frequencies=dict(sorted(word_frequencies.items(), key=lambda i:(-i[1], i[0])))
    # sorting words' frequencies in descending order and using increasing alphabetical order as the tie-breaker
    f_out = open(argv[2], "a")
    f_out.write("{:24}:\n".format("Words and Frequencies"))
    for i, ele in enumerate(sorted_word_frequencies):
        if i == len(sorted_word_frequencies) - 1:
            f_out.write("{:24}: {:.4f}".format(ele, sorted_word_frequencies[ele]))  #checking if it is the last line
        else:
            f_out.write("{:24}: {:.4f}\n".format(ele,sorted_word_frequencies[ele]))



def main():
    statistics_of_text()
    frequencies_of_words()


if __name__=="__main__":
    main()










        



















































































































