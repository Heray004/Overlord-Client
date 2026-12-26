from datetime import datetime
import json
import pyaudio
from vosk import Model, KaldiRecognizer


class Record:
    def __init__(self, device, **kwargs):
        super().__init__(**kwargs)
        self.model = Model(r"vosk-model-small-ru-0.22")
        self.p = pyaudio.PyAudio()
        self.device = device
        self.microphone_start()

    def microphone_start(self):
        numdevices = self.p.get_host_api_info_by_index(0).get('deviceCount')
        for i in range(0, numdevices):
            if (self.p.get_device_info_by_host_api_device_index(0, i).get('maxInputChannels')) > 0:
                if self.device in self.p.get_device_info_by_host_api_device_index(0, i).get('name'):
                    device_id = i
                    self.device_model = KaldiRecognizer(self.model, 16000)
                    try:
                        self.device_stream = self.p.open(
                            format=pyaudio.paInt16,
                            channels=1, rate=16000,
                            input=True,
                            frames_per_buffer=4000,
                            input_device_index=device_id
                        )
                        self.device_stream.start_stream()
                        print(f"Микрофон {self.device} найден")
                    except:
                        self.device_stream = None
                        print(f"Микрофон {self.device} не найден")
        return self.device

    def listen(self):
        while True:
            data = self.device_stream.read(4000, exception_on_overflow=False)
            if self.device_model.AcceptWaveform(data) and len(data) > 0:
                answer = json.loads(self.device_model.Result())
                if answer["text"]:
                    yield answer["text"], self.device

    def listen_one_msg(self):
        while True:
            data = self.device_stream.read(4000, exception_on_overflow=False)
            if self.device_model.AcceptWaveform(data) and len(data) > 0:
                answer = json.loads(self.device_model.Result())
                if answer["text"]:
                    return answer["text"], self.device
