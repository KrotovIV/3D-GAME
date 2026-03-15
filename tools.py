from settings import *
import datetime
import logging

def mapping(x, y):
    # the corresponding tile position
    return (x // TILE) * TILE, (y // TILE) * TILE

def log(e):
    print('---- EXEPTION ----')
    time = str(datetime.datetime.now())
    time = time[8:10] + '.' + time[5:7] + '.' + time[2:4] + ' ' + time[11:13] + '-' + time[14:16]
    log_file_name = time + '.txt'
    logging.basicConfig(filename=LOG_FILE_PATH + log_file_name)
    logging.exception(e)