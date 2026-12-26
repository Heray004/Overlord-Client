from datetime import datetime
from VoiceRec.Record import Record
#from VoiceRec.DatabaseInsert import DatabaseInsert
from Base.BaseFunction import BaseFunction
from VoiceRec.mqtt_data import username, pwd, broker
import paho.mqtt.client as mqtt
import json


class OverlordClient(Record, BaseFunction): # DatabaseInsert
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.server_is_alive = "offline"
        self.__OverLordServer = "Overlord/main"
        self.__OverLordAnswer = "Overlord/answer"
        self.__OverLordAlive = "Overlord/alive"
        self.__OverLordResult = "Overlord/result"
        self.__client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.__client.username_pw_set(username, pwd)
        self.__client.on_connect = self._on_connect
        self.__client.on_message = self._on_message
        self.__client.connect_async(broker, 1883, 60)
        self.__client.loop_start()

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        print("Подключение к протоколу связи M.Q.T.T.:", reason_code)
        client.subscribe(self.__OverLordAnswer)
        client.subscribe(self.__OverLordAlive)
        client.subscribe(self.__OverLordResult)

    def _on_message(self, client, userdata, msg):
        payload = msg.payload.decode("utf-8")
        if msg.topic == self.__OverLordAlive:
            self.server_is_alive = payload == "online"
            print("Overlord System:", "online" if self.server_is_alive else "offline", "\n")
        elif msg.topic == self.__OverLordResult:
            print(payload)
        elif msg.topic == self.__OverLordAnswer:
            try:
                req = json.loads(payload)
                method = req["method"]
                argum = req.get("args", {})
                func = getattr(self, method, None)
                if func is None or not getattr(func, "_rpc", False):
                    raise AttributeError("метод недоступен")
                result = func(**argum)
                print(f"{method}, {argum}: {result}")
            except json.JSONDecodeError:
                print(payload)
            except AttributeError:
                print("метод недоступен")
            except Exception as e:
                print("Ошибка вызова:", repr(e))

    def cycle(self):
        try:
            while True:
                for text, mic in self.listen():
                    print(f"{mic} >>> {text}")
                    if self.server_is_alive is True:
                        self.__client.publish(self.__OverLordServer, f"{datetime.now()}|{mic}|{text}", qos=1)
                    else:
                        print("OverLord is offline")
                    # self.add_voice(mic=mic, text=text)
        finally:
            self.__client.loop_stop()
            self.__client.disconnect()


if __name__ == "__main__":
    device = "Petlya"   # "fifine"
    OverlordClient(device=device).cycle()
