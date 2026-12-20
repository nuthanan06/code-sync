class Solution(object):
    def carFleet(self, target, position, speed):
        times = [ (position[x], float((target - position[x]))/speed[x]) for x in range(len(position))]
        fleet_count = 1
        times.sort(key=lambda x: -x[0])

        slowest = times[0][1]
        for __, time in times:
            if slowest < time:
                fleet_count += 1
                slowest = time
            

        return fleet_count