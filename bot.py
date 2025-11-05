#!/usr/bin/env python3
import sys, json, random
import math

random.seed(1)
first_tick = True

def manhattan_distance(bot, gem):
    return abs(bot[0] - gem[0]) + abs(bot[1] - gem[1])

for line in sys.stdin:
    data = json.loads(line)
    
    if first_tick:
        config = data.get("config", {})
        width = config.get("width")
        height = config.get("height")
        print(f"Random walker (Python) launching on a {width}x{height} map",
              file=sys.stderr, flush=True)

    bot = data['bot']
    visible_gems = data['visible_gems']
    
    bx = bot[0]
    by = bot[1]
    move = None
    
    if visible_gems:
        closest_gem = None
        closest_dist = float('inf')  
        
        for gem in visible_gems:
            gx, gy = gem['position']
            dist = manhattan_distance(bot, gem['position'])
            if dist < closest_dist:
                closest_dist = dist
                closest_gem = gem
        
        if closest_gem:
            gx, gy = closest_gem['position']
            
            if gy < by:  
                move = "N"  
            elif gy > by:  
                move = "S"  
            elif gx < bx:  
                move = "W"  
            elif gx > bx:  
                move = "E"  

    if move is None:
        move = random.choice(["N", "S", "E", "W"])
    
    print(move, flush=True)
    first_tick = False
