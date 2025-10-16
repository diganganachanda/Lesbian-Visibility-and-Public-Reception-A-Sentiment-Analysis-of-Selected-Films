# -*- coding: utf-8 -*-
"""
Created on Mon Mar  3 11:46:54 2025

@author: subha
"""
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt

file1 = open("ajeebdastaansgooglereviewsbetter.txt","r")
file2 = open("FilteredCommentsGoogle.txt","r")
file3 = open("commimdbunfilt.txt","r")
file4 = open("CommentsfromIMDb.txt","r")
content1 = file1.read()
content2 = file2.read()
content3 = file3.read()
content4 = file4.read()
print(len(content3))
l=[]
lfilt = []
lim = []
lunfiltim = []

for i in range(0,len(content1)):
    if content1[i:i+6] == "###???":
        j = 1
        #print("myaao")
        while (content1[i+2+j:i+j+8] != "###???") and (j <= len(content1) - i):
            j+=1
        l.append(content1[i+7:i+1+j])
l = l[0:len(l)-1]        
for i in range(0,len(content2)):
    if content2[i:i+6] == "###???":
        j = 1
        #print("myaao")
        while (content2[i+2+j:i+j+8] != "###???") and (j <= len(content2) - i):
            j+=1
        lfilt.append(content2[i+7:i+1+j])
lfilt = lfilt[0:len(lfilt)-1] 

for i in range(0,len(content3)):
    if content3[i:i+6] == "###???":
        print(i)
        j = 1
        #print("myaao")
        while (content3[i+2+j:i+j+8] != "###???") and (j <= len(content3) - i):
            j+=1
        lim.append(content3[i+6:i+1+j])
lim = lim[0:len(lim)-1]
print("Lim size",len(lim)) 
for i in range(0,len(content4)):
    if content4[i:i+6] == "###???":
        j = 1
        #print("myaao")
        while (content4[i+2+j:i+j+8] != "###???") and (j <= len(content4) - i):
            j+=1
        lunfiltim.append(content4[i+6:i+1+j])
lunfiltim = lunfiltim[0:len(lunfiltim)-1]     

# Download required NLTK resource
#nltk.download('vader_lexicon')

# Initialize Sentiment Analyzer
sia = SentimentIntensityAnalyzer()
sentimlist = []
for text in l:
    sentences = text.split(".")
    
    # Perform sentiment analysis
    sentiment_scores = [sia.polarity_scores(sentence)["compound"] for sentence in sentences if sentence.strip()]
    
    # Categorize sentiment
    positive = sum(1 for score in sentiment_scores if score > 0.05)
    negative = sum(1 for score in sentiment_scores if score < -0.05)
    neutral = sum(1 for score in sentiment_scores if -0.05 <= score <= 0.05)
    if positive >= negative and positive >= neutral:
        sentimlist.append(1)
    elif negative >= neutral and negative >= positive:
        sentimlist.append(-1)
    else:
        sentimlist.append(0)
sentimlistfilt = []        
for text in lfilt:
    sentences = text.split(".")
    
    # Perform sentiment analysis
    sentiment_scores = [sia.polarity_scores(sentence)["compound"] for sentence in sentences if sentence.strip()]
    
    # Categorize sentiment
    positive = sum(1 for score in sentiment_scores if score > 0.05)
    negative = sum(1 for score in sentiment_scores if score < -0.05)
    neutral = sum(1 for score in sentiment_scores if -0.05 <= score <= 0.05)
    if positive >= negative and positive >= neutral:
        sentimlistfilt.append(1)
    elif negative >= neutral and negative >= positive:
        sentimlistfilt.append(-1)
    else:
        sentimlistfilt.append(0)
fin_score = []
sentimimdbfilt = []
for text in lim:
    sentences = text.split(".")
    
    # Perform sentiment analysis
    sentiment_scores = [sia.polarity_scores(sentence)["compound"] for sentence in sentences if sentence.strip()]
    
    # Categorize sentiment
    positive = sum(1 for score in sentiment_scores if score > 0.05)
    negative = sum(1 for score in sentiment_scores if score < -0.05)
    neutral = sum(1 for score in sentiment_scores if -0.05 <= score <= 0.05)
    if positive >= negative and positive >= neutral:
        sentimimdbfilt.append(1)
    elif negative >= neutral and negative >= positive:
        sentimimdbfilt.append(-1)
    else:
        sentimimdbfilt.append(0)

sentimimdbunfilt = []
for text in lunfiltim:
    sentences = text.split(".")
    
    # Perform sentiment analysis
    sentiment_scores = [sia.polarity_scores(sentence)["compound"] for sentence in sentences if sentence.strip()]
    
    # Categorize sentiment
    positive = sum(1 for score in sentiment_scores if score > 0.05)
    negative = sum(1 for score in sentiment_scores if score < -0.05)
    neutral = sum(1 for score in sentiment_scores if -0.05 <= score <= 0.05)
    if positive >= negative and positive >= neutral:
        sentimimdbunfilt .append(1)
    elif negative >= neutral and negative >= positive:
        sentimimdbunfilt .append(-1)
    else:
        sentimimdbunfilt.append(0)
fin_score = []
#for i in sentimlist:
#    (positive,negative,neutral) = i
#    m =  positive + negative + neutral
#    if positive/m >= 1/3:
##        fin_score.append(0)
#    elif 
positive = 0
negative = 0
neutral = 0
for i in sentimlist:
    if i == 1:
        positive+=1
    elif i == -1:
        negative+=1
    else:
        neutral+=1
#labels = ['Positive', 'Negative', 'Neutral']
#sizes = [positive, negative, neutral]
#colors = ['green', 'red', 'gray']
#plt.figure(figsize=(6, 6))
#plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=140)
#plt.title("Sentiment Analysis Distribution")
#plt.show()
positivefilt = 0
negativefilt = 0
neutralfilt = 0
for i in sentimlistfilt:
    if i == 1:
        positivefilt+=1
    elif i == -1:
        negativefilt+=1
    else:
        neutralfilt+=1
        
positiveimdb = 0
negativeimdb = 0
neutralimdb = 0
for i in sentimimdbfilt:
    if i == 1:
        positiveimdb+=1
    elif i == -1:
        negativeimdb+=1
    else:
        neutralimdb+=1


positiveimdbun = 0
negativeimdbun = 0
neutralimdbun = 0
for i in sentimimdbunfilt:
    if i == 1:
        positiveimdbun+=1
    elif i == -1:
        negativeimdbun+=1
    else:
        neutralimdbun+=1
labels = ['Positive', 'Negative', 'Neutral']
sizes = [positive, negative, neutral]
colors = ['green', 'red', 'gray']
plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=140)
plt.title("Sentiment Analysis Distribution of Unfiltered Comments")
plt.show()
labels = ['Positive', 'Negative', 'Neutral']
sizes = [positivefilt, negativefilt, neutralfilt]
colors = ['green', 'red', 'gray']
plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=140)
plt.title("Sentiment Analysis Distribution of Filtered Comments from Google")
plt.show()

labels = ['Positive', 'Negative', 'Neutral']
sizes = [positiveimdb, negativeimdb, neutralimdb]
colors = ['green', 'red', 'gray']
plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=140)
plt.title("Sentiment Analysis Distribution of Comments from Google")
plt.show()
labels = ['Positive', 'Negative', 'Neutral']
sizes = [positiveimdbun, negativeimdbun, neutralimdbun]
colors = ['green', 'red', 'gray']
plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=140)
plt.title("Sentiment Analysis Distribution of Comments from IMDb ")
plt.show()


# Output sentiment summary
positive, negative, neutral