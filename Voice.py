from VoiceRec.Record import Record
from VoiceRec.DatabaseInsert import DatabaseInsert


class OverlordClient(Record, DatabaseInsert):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def cycle(self):
        while True:
            for text, mic in self.listen():
                print(text, mic)
                self.add_voice(mic=mic, text=text)


if __name__ == "__main__":
    devices = {}
    devices_name = ["fifine", "Webcam"]  # , "Petlya"]
    for i in devices_name:
        devices[i] = [None, None, None]
    Over = OverlordClient(devices=devices)
    Over.cycle()
