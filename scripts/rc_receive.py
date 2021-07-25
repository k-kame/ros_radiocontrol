#!/usr/bin/env python
# -*- coding: utf-8 -*-

# -----
# 各種インポート
import rospy

# -----
# 各種定数定義
DT = 10

class rc_receive():
    # -----
    # ノード初期化
    def __init__(self):
        # ros_radiocontrol のサブスクライバ

        # モーターのパブリッシャ

    ### -----
    # 各種関数


    ### -----
    # メインループ
    def run(self):
        self.rate = rospy.Rate(DT)

if __name__ == '__main__':
    # ノード初期化
    rospy.init_node('rc_receive', log_level=rospy.DEBUG)

    # メイン関数の呼び出し
    rc_receive().run()
