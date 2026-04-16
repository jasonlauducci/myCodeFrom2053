def keeponteam(averages): 
    '''
    below a .200 batting average in baseball is widely considered 
    unacceptable for a player and often leads to releasing them
    for a lineup of hitters, this function tells you how many you should keep on the team
    based on who has a high enough batting average
    '''
    bad = 0
    for i in range(len(averages)):
        if i < .2:
            bad += 1
    return len(averages) - bad

#real lineup data from each team's last 2025 regular season game
yankees = [.235, .255, .331, .272, .273, .219, .212, .208, .266]
pirates = [.227, .260, .245, .239, .249, .218, .232, .200, .139]
angels = [.238, .232, .236, .179, .198, .250, .182, .190, .203]

keeponteam(yankees)
keeponteam(pirates)
keeponteam(angels)


def remove_six_seven(listnums): 
    '''
    to get rid of the 6 7 trend, this function removes all instances of 6 or 7 in the list.
    it iterates through the list, checks if an element is not 6 or 7,
    and if not, appends that good element to a new list                   
                                          
     '''       
    newlist = []
    for i in range(len(listnums)):
        if listnums[i] != 6 and listnums[i] != 7:
            newlist.append(listnums[i])
    return newlist

test1 = [1,2,3,4,5,6,7,8]
test2 = [5,6,7,5,6,7,5,6,7]
test3 = [7,6,0,2,6,2,8,4,7]

remove_six_seven(test1)
remove_six_seven(test2)
remove_six_seven(test3)