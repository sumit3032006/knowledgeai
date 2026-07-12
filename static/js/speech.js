
class SpeechService {
    constructor() {
        this.recognition = null;
        if ('webkitSpeechRecognition' in window) {
            this.recognition = new webkitSpeechRecognition();
            this.recognition.continuous = false;
            this.recognition.interimResults = false;
        }
    }

    startListening(onResult, onError) {
        if (!this.recognition) return;
        this.recognition.onresult = (event) => onResult(event.results[0][0].transcript);
        this.recognition.onerror = onError;
        this.recognition.start();
    }

    speak(text) {
        if ('speechSynthesis' in window) {
            const utterance = new SpeechSynthesisUtterance(text);
            window.speechSynthesis.speak(utterance);
        }
    }
}

const speechService = new SpeechService();
