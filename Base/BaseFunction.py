import pyautogui
import webbrowser
from sys import exit as _EXIT
from os import system
from keyboard import write


def rpc(func):
    func._rpc = True
    return func


class BaseFunction:
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    @rpc
    def music(self, key='playpause', **kwargs):
        try:
            pyautogui.press(key)
            return "executed"
        except:
            return "deny"


    # def insert_request(self, **kwargs):
    #     text = self.merge_text(self.listen_one_msg())
    #     write(text)
    #     pyautogui.press('enter')
    #
    # def search_youtube(self, **kwargs):
    #     text = self.merge_text(self.listen_one_msg())
    #     text = text.replace(" ", "+")
    #     webbrowser.open_new_tab(rf"https://www.youtube.com/results?search_query={text}")

    @rpc
    def param_vol(self, **kwargs):
        try:
            system('C:\Windows\explorer.exe ms-settings:apps-volume')
            return "executed"
        except:
            return "deny"

    # def vol_down(self):
    #     pyautogui.press('volumedown')
    #
    # def vol_up(self):
    #     pyautogui.press('volumeup')

    @rpc
    def open_dota(self, **kwargs):
        try:
            webbrowser.open("steam://rungameid/570")
            return "executed"
        except:
            return "deny"

    @rpc
    def eexit(self, **kwargs):
        _EXIT(7)

    @rpc
    def reload(self, **kwargs):
        raise OSError


    @rpc
    def restart_PC(self, **kwargs):
        try:
            system('shutdown /r /t 3')
            return "executed"
        except:
            return "deny"
        #EXIT(7)

    @rpc
    def off_PC(self, **kwargs):
        try:
            system('shutdown /s /t 3')
            return "executed"
        except:
            return "deny"
        #EXIT(7)

