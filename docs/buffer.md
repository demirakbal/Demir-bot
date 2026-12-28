# LinkedIn publishing through Buffer

The [optional Python client](../examples/buffer_publisher.py) takes a text file from draft to an approved Buffer submission. It runs separately from Codex. You can try drafting and reviewing without a Buffer account. Only `channels` and `dispatch` contact Buffer.

## Try it offline

Use Python 3.11 or later. Run the following from the repository root in a macOS or Linux shell. The client uses the Python standard library. The test suite creates temporary databases and substitutes a fake API.

```sh
python3 examples/test_buffer_publisher.py
python3 examples/buffer_publisher.py --help
```

To practise with a sample draft outside the repository, run the following in a fresh directory. Replace the path to the checkout.

```sh
publisher="/path/to/Demir-bot/examples/buffer_publisher.py"
mkdir -p "$HOME/.demir-bot-drafts"
cd "$HOME/.demir-bot-drafts"
printf '%s\n' 'A timeout and an unknown barcode need different recovery steps.' > example.txt
python3 "$publisher" draft --channel example-only --file example.txt --mode addToQueue
python3 "$publisher" list
```

The draft command prints a job ID. Use that number in place of `1`. The sample channel is deliberately a placeholder.

```sh
python3 "$publisher" show 1
python3 "$publisher" cancel 1
```

## Connect your own LinkedIn channel

1. Connect the intended LinkedIn profile or page in Buffer. Use Buffer’s [account and API setup instructions](https://developers.buffer.com/guides/your-first-post.html).
2. Run `python3 "$publisher" channels` from an interactive terminal. Enter your API key at the hidden prompt. Keep it out of chat, command arguments, code and screenshots.
3. Match the displayed channel name and ID to the intended destination. If you cannot identify it, stop and check the connection in Buffer.
4. Save the reviewed post as a private UTF-8 text file. You can use the [LinkedIn tone survey](tone-setup.md#linkedin-survey) before drafting. Replace the example channel ID and filename below.

```sh
python3 "$publisher" draft --channel YOUR_CHANNEL_ID --file post.txt --mode addToQueue
```

| Mode | What Buffer should do on submission |
| --- | --- |
| `addToQueue` | Add the post to the channel queue. |
| `shareNext` | Use the next available slot. |
| `shareNow` | Publish immediately. |
| `customScheduled` | Schedule for the future time supplied with `--due`, for example `2030-05-07T09:00:00+02:00`. |

The client stores scheduled times in UTC. Review the date and offset before submitting. See Buffer’s [scheduling example](https://developers.buffer.com/examples/create-scheduled-post.html).

## Approve a real submission

**Live action.** The final confirmation in `dispatch` submits the post to Buffer. A queued or scheduled post may go live later without another prompt. Use the actual draft ID in place of `2`.

```sh
python3 "$publisher" show 2
python3 "$publisher" dispatch 2
```

Review the destination name, channel ID, text, mode and time. Type the exact confirmation phrase only when ready. Any other input leaves the draft unchanged. To revise a draft, cancel it and create another from the revised file. Editing the input file never changes a saved job.

## What happens after approval

The client reserves the job in SQLite before sending the GraphQL mutation. A second process cannot reserve the same draft. The local queue rejects an identical text, channel, mode and time combination, including a cancelled job. Separate machines or databases do not share this protection.

| State | Meaning and next step |
| --- | --- |
| `draft` | Review, cancel or approve it. |
| `held` | A submission started without a confirmed local receipt. Check Buffer before taking any further action. |
| `accepted` | Buffer returned a post ID or you recorded one manually. Check Buffer for delivery status. |
| `cancelled` | The draft was cancelled locally before dispatch. |

If Buffer accepted a held post, match the account, text and schedule, then record its actual post ID with `python3 "$publisher" reconcile 2 --receipt VERIFIED_POST_ID`. This updates the local record only. If the result is uncertain, leave it held. Do not create another copy to force a retry. Manage submitted posts in Buffer.

## Storage and scope

The local queue at `~/.demir-bot-buffer/queue.sqlite3` stores plaintext drafts, channel IDs, schedules and receipts. Keep it private. The client requests the API key for each live command and does not store it in SQLite. Do not commit the queue, keys or draft files.

This example supports text posts only. The [offline tests](../examples/test_buffer_publisher.py) exercise the local workflow with mocked API responses. No live post was used to verify this example. Account permissions, service limits and actual delivery depend on Buffer and LinkedIn.
