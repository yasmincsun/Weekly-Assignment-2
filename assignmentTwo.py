def assignmentTwo(): 
    lineCount = 1; 
    twenTwoCount = 0; 
    extractedLine = ""; 
    splitLine = ""; 
    file = open("ingest_this.txt", "r")

    with open('ingest_this.txt') as taylor:
        for line in taylor:
            twenTwoCount = 0
            extractedLine = line; 
            splitLine = str.split(extractedLine)
            for item in splitLine:
                if item == "22": 
                    twenTwoCount+=1;
            print ("Line", lineCount,"- 22,", twenTwoCount, " times")
            lineCount+=1
    file.close()

assignmentTwo()