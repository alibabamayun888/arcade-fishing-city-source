# -*- coding=utf-8 -*-
'''
Created on 2016年4月6日

@author: liaoxx
'''
import random, time
import freetime.util.log as ftlog
from fish.entity.event import CatchEvent, LeaveTableEvent
from freetime.core.timer import FTTimer
from freetime.entity.msg import MsgPack
from fish.entity.config import FISH_GAMEID
from fish.entity.msg import GameMsg
from fish.entity import config
from fish.servers.util.rpc import remote_table
from fish.entity import util
from fish.entity.timer import FishTableTimer

class TimeLimitTask(object):
    def __init__(self, table, player):
        self.table = table
        self.player = player
        self.userId = player.userId
        self._init()
                
    def _init(self):
        self.taskLevel = 1
        self.state = 0
        self.currentTask = None
        self.targetFIds = []
        self.usersData = {}
        self.startTimer = FishTableTimer(self.table)
        self.endTimer = FishTableTimer(self.table)
        self.taskId = ""
        
        
    def taskReady(self, taskLevel):
        if self.state == 1 or self.state == 2:
            ftlog.debug("TimeLimitTask is running")
            return
        self._init()
        self.state = 1
        self.taskId = "%d-%d-%d" % (self.table.tableId, int(time.time()), self.userId)
        taskConf = config.getTlmtTaskConf()
        ftlog.debug("TimeLimitTask,conf", taskConf)
        self.taskLevel = taskLevel        
        tasks = taskConf.get(self.taskLevel)
        ftlog.debug("TimeLimitTask,tasks", tasks)
        if len(tasks) == 0:
            ftlog.warn("TimeLimitTask tasks empty ")
            self.state = 3
            return
        if len(self.table.getBroadcastUids()) == 0:
            ftlog.warn("table empty TimeLimitTask")
            self.state = 3
            return
        self.currentTask = random.choice(tasks)
        self.targetFIds = self.currentTask["targets"].keys()
        self.usersData = {"score": 0, "catch":{}}
        readySeconds = self.currentTask["readySeconds"]
        msg = MsgPack()
        msg.setCmd('tlmt_task')
        msg.setResult('gameId', FISH_GAMEID) 
        msg.setResult('action', "ready")
        msg.setResult('taskId', self.currentTask["taskId"])    
        msg.setResult('score', self.currentTask["reward"])
        GameMsg.send_msg(msg, self.userId)
        self.startTimer.setup(readySeconds, "tlmt_task_start", {"userId": self.userId, "seatId": self.player.seatId})
        
    def taskStart(self, *argl):
        msg = MsgPack()
        msg.setCmd('tlmt_task')
        msg.setResult('gameId', FISH_GAMEID) 
        msg.setResult('action', "start")
        msg.setResult('taskId', self.currentTask["taskId"])   
        msg.setResult('timeLong', self.currentTask["timeLong"]) 
        score = self.currentTask["reward"]
        msg.setResult('score', score)
        GameMsg.send_msg(msg, self.userId)
        self.endTimer.setup(self.currentTask["timeLong"], "tlmt_task_end", {"userId": self.userId, "seatId": self.player.seatId})
        self.state = 2
            
    def taskEnd(self, *argl, **argd):
        if self.state != 2:
            ftlog.error("taskEnd, task not start yet")
            return
        self.state = 3
        reward = False
        if self._checkFinished(self.usersData.get("catch", {})):
            reward = True
            score = self.currentTask["reward"]
            self.player.matchPlayer.addScore(score)
        msg = MsgPack()
        msg.setCmd('tlmt_task')
        msg.setResult('gameId', FISH_GAMEID) 
        msg.setResult('action', "finish")
        msg.setResult('taskId', self.currentTask["taskId"])   
        if reward:            
            msg.setResult('score', score) 

        GameMsg.send_msg(msg, self.userId) 
        
    def dealLeaveTable(self, event):   
        ftlog.debug("xxootask user leave1:", event.userId, self.taskId)  
        if self.state == 3 :
            return
        ftlog.debug("xxootask user leave2:", event.userId, self.taskId)
        userId = event.userId
        if self.userId == userId:   
            self.state = 3                 
            self.startTimer.cancel()
            self.endTimer.cancel()
            ftlog.info("tlmt_task end", self.userId, self.table.tableId)
            
    def dealCatchEvent(self, event):
        ftlog.debug("dealCatchEvent:", str(event.__dict__))
        if self.state != 2:
            return 
        ftlog.debug("valid event", str(event.__dict__))
        userId = event.userId
        fId = event.fishId  
        if fId not in  self.targetFIds:
            ftlog.debug("invalid fid", fId, self.targetFIds)
            return             
        if userId != self.userId:
            ftlog.debug("invalid userId", userId, self.userId)
            return
        fishConf = config.getFishConf(fId)
        if not fishConf:
            ftlog.warn("can not get fishconf:", fId)
            return
        
        value = fishConf.get("value")
        if fId not in self.usersData["catch"]:
            self.usersData["catch"][fId] = 0
        if self.usersData["catch"][fId] >= self.currentTask["targets"][fId]["fishNum"]:
            ftlog.debug("already full", userId, fId)
            return
        self.usersData["catch"][fId] += 1
        self.usersData["score"] += value        

              
        if self._checkFinished(self.usersData["catch"]):
            self.endTimer.cancel()
            self.taskEnd()
            return            
         
    def _checkFinished(self, userCatch): 
        finished = True
        for target in self.currentTask["targets"].values():
            fId = target["fishId"]
            fNum = target["fishNum"]
            if fId not in userCatch or fNum > userCatch[fId]:
                finished = False
                break
        ftlog.debug("dealCatchEvent, _checkFinished,", userCatch, finished)
        return finished
           
        
        
    




    