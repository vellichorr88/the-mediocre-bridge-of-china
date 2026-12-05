'''Semantic Similarity: starter code

Author: Michael Guerzhoy. Last modified: Nov. 20, 2023.
'''

import math


def norm(vec):
    '''Return the norm of a vector stored as a dictionary, as
    described in the handout for Project 3.
    '''

    sum_of_squares = 0.0
    for x in vec:
        sum_of_squares += vec[x] * vec[x]

    return math.sqrt(sum_of_squares)

def cosine_similarity(vec1, vec2):
    '''Return the cosine similarity of two vectors using norm function'''
    uv =0 # dot product of the two vectors

    for word in vec1:
        if word in vec2:
            uv += vec1[word] * vec2[word]

    sin = uv / (norm(vec1) * norm(vec2))

    return sin


def build_semantic_descriptors(sentences):
    '''Return a dictionary mapping each word to its semantic descriptor'''
    d = {}

    for sentence in sentences:
        # word list excluding duplicate words
        w_list = []

        for word in sentence:
            if word not in w_list:
                w_list.append(word)

        for word in w_list:
            if word not in d:
                # create an empty descriptor if it's first time to see this 'word'
                d[word] = {}

            # count every other word that appears in same sentence
            for other_w in w_list:
                if other_w != word: # skip the word itself
                    if other_w not in d[word]:
                        d[word][other_w] = 1
                    else:
                        d[word][other_w] += 1

    return d


def build_semantic_descriptors_from_files(filenames):
    '''Return the semantic descriptors of all words in the given files,
    treating the files as a single text'''
    text = ""

    for filename in filenames:
        file = open(filename, "r", encoding="latin1")
        text += file.read() + " " 
        # add space to keep words from different files apart
        file.close()

    text = text.lower()

    text = text.replace("!", ".")
    text = text.replace("?", ".")

    sentences = text.split(".")

    punctuation = ["--", "-", ",", ":", ";"]
    sentence_L = [] # a list of word lists

    for s in sentences:
        for p in punctuation:
            s = s.replace(p, " ")

        words = s.split()

        if len(words) > 0:
            sentence_L.append(words)

    return build_semantic_descriptors(sentence_L)


def most_similar_word(word, choices, semantic_descriptors, similarity_fn):
    best_word = choices[0]
    best_score = -100
    worst_word = choices[0]
    worst_score = 10000000

    for choice in choices:
        # if the simularity cannot be computed, set the score as -1
        if word not in semantic_descriptors:
            score = -1
        elif choice not in semantic_descriptors:
            score = -1
        elif len(semantic_descriptors[word]) == 0:
            score = -1
        elif len(semantic_descriptors[choice]) == 0:
            score = -1
        else:
            # compute the score with similarity_fn function
            score = similarity_fn(semantic_descriptors[word], semantic_descriptors[choice])

        # keep update highest score and best word
        if score > best_score:
            best_score = score
            best_word = choice
        if score < worst_score:
            worst_score = score
            worst_word = choice

    return best_word, worst_word


def run_similarity_test(filename, semantic_descriptors, similarity_fn):
    '''Return the percentage of questions answered correctly'''
    file = open(filename, "r", encoding="latin1")
    lines = file.readlines()
    file.close()

    total = 0
    correct = 0

    for line in lines:
        words = line.split()

        # skip blank or too short lines
        if len(words) < 2:
            continue
        word = words[0]
        answer = words[1] 
        choices = words[1:] 

        # pick the most similar word and compare it with the answer
        guess = most_similar_word(word, choices, semantic_descriptors, similarity_fn)

        if guess == answer:
            correct += 1
        total += 1

    # avoid dividing by 0
    if total == 0:
        return 0.0

    # convert to a percentage
    return (correct / total) * 100.0

if __name__ == "__main__":
    sem_descriptors = build_semantic_descriptors_from_files(["wp.txt", "sw.txt"])


    res = run_similarity_test("test.txt", sem_descriptors, cosine_similarity)


    print(res, "of the guesses were correct")