#!/usr/bin/env python
# -*- coding: utf-8 -*-

from logging import DEBUG, INFO, WARNING, ERROR, CRITICAL


JID = 'orz@orz.chat/bot'
password = 'replace-xmpp-passwd'
server = ('127.0.0.1', 5222)
root = ['root@orz.chat']  # the biggest, the most dangerous privilege
admins = ['root@orz.chat']
datafile = 'data/data.db'  # will be automatically created

command_prefix = '-/)－—'  # A message starting with one of these characters will trigger a specific command

# '/-' will be replaced by command_prefix[0], for '/', type '//'
welcome_message = '欢迎加入 Orz 群！'

group_nick = 'H₂Orz 水群'
group_topic = 'H₂Orz 水群'

# do not include nicknames in messages from these JIDs
# useful for bots and other automated global messages
omit_nickname_prefix = ["orzbot@orz.chat"]

# chat message logs
logsize = 500  # Messages are temporarily stored in log so that you can use -old
cmdlogsize = 500  # Commands are temporarily stored here.
store_log = True  # Logs stored in data file can be restored after restarting.

# program logs to console for debugging, available:
# DEBUG, INFO, WARNING, ERROR and CRITICAL (case sensitive!)
loglevel = INFO

# vim: et ft=python sts=4 sw=4 ts=4
