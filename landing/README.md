# Election motion-video landing page

Live: https://sendfast428-stack.github.io/my-project/election/ (GitHub Pages, served from the `election/` folder on `main`).
Source of truth: this `landing/` folder. Copy it into `election/` on `main` to publish.

## Standing rule (from Sayem)
Every time a new candidate video is finished, add it to the samples section here and republish.

1. Web copy: `ffmpeg -i <final>.mp4 -vf scale=720:-2 -c:v libx264 -crf 26 -preset slow -c:a aac -b:a 128k -movflags +faststart media/<name>.mp4`
2. Poster: `ffmpeg -ss <t> -i <final>.mp4 -frames:v 1 -update 1 -vf scale=720:-2 -q:v 4 media/<name>.jpg`
3. Add a `<figure class="sample">` block in `#samples` (caption: পদ · প্যাকেজ · দৈর্ঘ্য).
4. Commit here, then copy `landing/.` into `election/` on `main` and push (only that folder; never touch the portfolio `index.html`).
5. Remind Sayem to get the candidate's OK before showing their video.

Contacts: WhatsApp/IMO 01620141960, call only 01627113007, Facebook https://www.facebook.com/share/1AN494p9Xc/
