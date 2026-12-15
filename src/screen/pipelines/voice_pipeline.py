import io

import librosa
import numpy as np
import streamlit as st
from resemblyzer import VoiceEncoder, preprocess_wav


MIN_VOICE_SECONDS = 0.5


class AudioProcessingError(ValueError):
    pass


@st.cache_resource
def load_voice_encoder():
    return VoiceEncoder()


def _load_audio(audio_bytes):
    if not audio_bytes:
        raise AudioProcessingError("Record an audio clip before analyzing it.")

    try:
        audio, sample_rate = librosa.load(
            io.BytesIO(audio_bytes),
            sr=16000,
            mono=True,
        )
    except (OSError, RuntimeError, ValueError) as error:
        raise AudioProcessingError(
            "The audio could not be decoded. Please record it again."
        ) from error

    if audio.size == 0:
        raise AudioProcessingError("The audio recording is empty.")
    if not np.isfinite(audio).all():
        raise AudioProcessingError("The audio recording contains invalid samples.")

    return audio, sample_rate


def get_voice_embedding(audio_bytes):
    audio, sample_rate = _load_audio(audio_bytes)
    if audio.size < sample_rate * MIN_VOICE_SECONDS:
        st.warning("Record at least half a second of clear speech for voice enrollment.")
        return None

    try:
        wav = preprocess_wav(audio, source_sr=sample_rate)
        if wav.size == 0 or not np.isfinite(wav).all():
            raise AudioProcessingError("The voice recording could not be prepared.")
        embedding = np.asarray(
            load_voice_encoder().embed_utterance(wav),
            dtype=np.float32,
        )
    except (OSError, RuntimeError, ValueError) as error:
        if isinstance(error, AudioProcessingError):
            raise
        raise AudioProcessingError(
            "The voice profile could not be calculated. Please record it again."
        ) from error

    if embedding.ndim != 1 or embedding.size == 0 or not np.isfinite(embedding).all():
        raise AudioProcessingError("The voice encoder returned an invalid profile.")

    return embedding.tolist()


def identify_speaker(new_embedding, candidates_dict, threshold=0.65):
    if new_embedding is None or not candidates_dict:
        return None, 0.0

    try:
        new_vector = np.asarray(new_embedding, dtype=np.float32)
    except (TypeError, ValueError) as error:
        raise AudioProcessingError("The analyzed voice profile is invalid.") from error
    if new_vector.ndim != 1 or new_vector.size == 0:
        raise AudioProcessingError("The analyzed voice profile is invalid.")
    if not np.isfinite(new_vector).all():
        raise AudioProcessingError("The analyzed voice profile contains invalid values.")

    new_norm = np.linalg.norm(new_vector)
    if new_norm == 0:
        raise AudioProcessingError("The analyzed voice profile is empty.")
    new_vector = new_vector / new_norm

    best_sid = None
    best_score = -1.0

    for student_id, stored_embedding in candidates_dict.items():
        if stored_embedding is None:
            continue

        try:
            candidate = np.asarray(stored_embedding, dtype=np.float32)
        except (TypeError, ValueError) as error:
            raise AudioProcessingError(
                f"Student {student_id} has an invalid voice profile."
            ) from error

        if candidate.ndim != 1 or candidate.shape != new_vector.shape:
            raise AudioProcessingError(
                f"Student {student_id} has an incompatible voice profile. "
                "Please record their voice again."
            )
        if not np.isfinite(candidate).all():
            raise AudioProcessingError(
                f"Student {student_id} has an invalid voice profile."
            )

        candidate_norm = np.linalg.norm(candidate)
        if candidate_norm == 0:
            raise AudioProcessingError(
                f"Student {student_id} has an empty voice profile."
            )

        similarity = float(np.dot(new_vector, candidate / candidate_norm))
        if similarity > best_score:
            best_score = similarity
            best_sid = student_id

    if best_score >= threshold:
        return best_sid, best_score

    return None, best_score


def process_bulk_audio(audio_bytes, candidates_dict, threshold=0.65):
    if not candidates_dict:
        raise AudioProcessingError("No enrolled voice profiles are available.")

    audio, sample_rate = _load_audio(audio_bytes)
    try:
        segments = librosa.effects.split(audio, top_db=30)
    except (RuntimeError, ValueError) as error:
        raise AudioProcessingError(
            "Speech segments could not be detected in the recording."
        ) from error
    usable_segments = [
        (start, end)
        for start, end in segments
        if end - start >= sample_rate * MIN_VOICE_SECONDS
    ]
    if not usable_segments:
        raise AudioProcessingError(
            "No clear speech was detected. Record a longer, clearer audio clip."
        )

    try:
        encoder = load_voice_encoder()
    except (OSError, RuntimeError, ValueError) as error:
        raise AudioProcessingError(
            "The voice recognition model could not be loaded."
        ) from error
    identified_results = {}

    for start, end in usable_segments:
        try:
            wav = preprocess_wav(audio[start:end], source_sr=sample_rate)
            if wav.size == 0 or not np.isfinite(wav).all():
                continue
            embedding = encoder.embed_utterance(wav)
        except (OSError, RuntimeError, ValueError) as error:
            raise AudioProcessingError(
                "Voice analysis failed while extracting a speaker profile."
            ) from error

        student_id, score = identify_speaker(
            embedding,
            candidates_dict,
            threshold,
        )

        if student_id is not None:
            if student_id not in identified_results or score > identified_results[student_id]:
                identified_results[student_id] = score

    return identified_results
