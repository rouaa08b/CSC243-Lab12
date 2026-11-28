# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 22:39:22 2026

@author: User
"""


scores = {}
teams = {}
file = open('players.txt', 'r')
for line in file:
    line=line.strip()
    if line != '':
        i = line.split()
        name = i[0]
        points = int(i[1])
        team = i[2]
        scores[name]= points
        if team not in teams:
            teams[team]=[]
        teams[team].append(name)
        
file.close()
def points_by_team(scores, teams):
    d = {}
    for team in teams:
        total = 0
        for player in teams[team]:
            total += scores[player]
        d[team] = total
    return d
print("Scores:", scores)
print("Teams:", teams)
print("Points by team:", points_by_team(scores, teams))
        
        
        
    