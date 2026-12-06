import librosa
import numpy as np
import io

def analyze_audio(audio_file):
    try:
        audio_data, sample_rate = librosa.load(
            io.BytesIO(audio_file.read()),
            sr=22050
        )

        duration = librosa.get_duration(
            y=audio_data,
            sr=sample_rate
        )

        rms = np.mean(
            librosa.feature.rms(y=audio_data)
        )

        zero_crossing = np.mean(
            librosa.feature.zero_crossing_rate(y=audio_data)
        )

        spectral_centroid = np.mean(
            librosa.feature.spectral_centroid(
                y=audio_data,
                sr=sample_rate
            )
        )

        return {
            "duration": round(duration, 2),
            "rms": round(float(rms), 4),
            "zero_crossing": round(float(zero_crossing), 4),
            "spectral_centroid": round(float(spectral_centroid), 2)
        }

    except Exception as error:
        return {"error": str(error)}