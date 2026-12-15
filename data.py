# -*- coding=utf-8 -*-
'''
Created on 2016年2月29日

@author: liaoxx
'''
import json, time
from poker.util.timestamp import getWeekStartTimestamp
from poker.entity.dao import gamedata, userdata
import freetime.util.log as ftlog
from poker.entity.dao import userchip


class FishData():

    # 各个字段的含义描述
    # lastlogin: 上次登陆时间，从2012/5/1以来的第N天
    # nslogin: 连续登陆天数
    # exp: 用户经验值
    # level: 用户等级
    # master_point: 历史雀神分
    # ... ...
    # ... ...
    # 后续如果要添加新的字段，直接在后面追加，为了兼容，不要删除任何字段
    config = [
        ['lastlogin', 0],
        ['nslogin', 0],
        ['exp', 0],
        ['level', 1],
        ['master_point', 0],
        ['gunLevel', 2101],
        ['lotteryFishNum', 0],
        ['lotteryPool', 0],
        ['userGuideStep', 0]
    ]

    @classmethod
    def getGameDataKeys(cls):
        keys = []
        for item in cls.config:
            keys.append(item[0])
        return keys

    @classmethod
    def getGameDataValues(cls):
        values = []
        for item in cls.config:
            values.append(item[1])
        return values

