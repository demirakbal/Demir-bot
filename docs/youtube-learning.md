# Learning from a video

Use the [YouTube learning skill](../plugins/demir-bot-pilot/skills/youtube-learning/SKILL.md) to connect an explanation to the moment it appears on screen. Share a video link or a clip you can provide, the relevant interval and what you want to understand.

## A four-second demo

Download [the silent MP4](../examples/visual-check.mp4) and attach it in a session with video support. Ask which setting changed, when it changed and which confirmation appeared. This synthetic clip gives you a known result to compare against.

| Inspection | What we observed |
| --- | --- |
| One frame per second across the clip | The retry delay was 750 ms at 1 second and 375 ms at 2 seconds. The retry count stayed at 3. |
| Ten frames per second from 1.1 to 2.1 seconds | The delay changed at 1.4 seconds. “Updated 362” was visible through 1.7 seconds and absent at 1.8 seconds. |

Both observations matched the generated clip. The finer sampling revealed the confirmation that the overview missed. This exercise used direct frame inspection. It required no YouTube account or external video analysis key.

Run `python3 -B examples/test_gemini_video.py` from the repository root to check URL handling, timing, preview mode, credentials, response parsing and errors. All seven offline checks passed on 28 December 2026. They use simulated responses. Live Gemini processing of a YouTube link remains unverified.

## Try a visual walkthrough

> Between 02:10 and 03:20, the instructor fixes a failed request. Compare the screen before and after the edit. Quote only the relevant identifier, explain the change and tell me which detail comes from the narration. Flag anything too small to read.

The times above are examples. Substitute the interval from your video.

1. **Find the moment.** Use captions or the supplied time range to narrow the search. Include a short interval before the change.
2. **Compare frames.** When visual access is available, inspect the state before the action, the action itself and the result. Narrow the interval when a menu, line of code or diagram appears briefly.
3. **Separate observations from interpretation.** Record what the speaker says, what the screen shows and what you infer. Label provider-generated scene descriptions separately from frames you can inspect.
4. **Check understanding.** Ask what would happen if the changed step were reversed. Connect the answer to the original timestamp.

| Evidence available | What it can support |
| --- | --- |
| Timestamped captions | Spoken explanations and the approximate location of a topic. |
| Readable frames or screenshots | Visible code, equations, labels and UI transitions. |
| Both | Whether the demonstration matches the narration. |

A link alone does not guarantee frame access. If the visual detail matters and the host cannot read it, supply a short clip or screenshots with timestamps. The [provider guide](../plugins/demir-bot-pilot/skills/youtube-learning/references/providers.md) explains how the skill handles missing transcripts and unavailable evidence.

## Use Gemini for a public video

The optional [Python helper](../plugins/demir-bot-pilot/skills/youtube-learning/gemini_video.py) requests analysis of one public YouTube interval. It uses Python 3.11+ and the standard library. In a clone of the repository, try the preview below. The URL is a sample from [Google's video documentation](https://ai.google.dev/gemini-api/docs/generate-content/video-understanding).

```sh
helper=plugins/demir-bot-pilot/skills/youtube-learning/gemini_video.py
url='https://www.youtube.com/watch?v=9hE5-98ZeCg'
python3 "$helper" "$url" --start 10 --end 30 --fps 1
```

This prints the request locally. It needs no key and makes no network call. Replace the URL and times with your own example. Always give absolute start and end times in whole seconds. The helper discards URL parameters such as share tokens and playback offsets.

For live analysis, use a video-capable model available to your Google account. Set `GEMINI_API_KEY` through your local secret manager or environment. Keep it out of chat, shell history and Git. Review the [provider's pricing](https://ai.google.dev/gemini-api/docs/pricing) and the request before continuing. Only use public videos. The client cannot determine visibility from the URL.

```sh
python3 "$helper" "$url" --start 10 --end 30 --fps 1 \
  --question "What changes on screen, and what does the narration explain?" \
  --send-public
```

This sends the public URL, interval, sampling rate and prompt to Google. Each invocation makes one request and may consume quota. Use `--model` to override the default model. Each request is limited by the client to ten minutes and 600 requested samples. Try 0.5 fps for a lecture overview or 5 fps for a few seconds around a rapid edit.

The JSON field `provider_analysis` contains Gemini's interpretation. Check critical details against the video. A provider error stops the request without an automatic retry. An offline preview does not establish that the video is available.

## Inspect an uploaded clip

On a host with a video viewer, attach an MP4 or WebM and ask Demir Bot to compare the frames around a specific change. A short clip can reveal a menu selection that the speaker never mentions. Give the original time offset if you want timestamps that point back into the full lecture. When the host cannot inspect a clip, screenshots of the relevant steps also work.
