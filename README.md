# YSLR Exchange
YSLR = average likes on the last 10 uploads / subscribers x 100

## Setup
1. In Google Cloud Console, create a project, enable "YouTube Data API v3", create an API key.
2. Create a GitHub repo (branch `main`) and upload these files, including the hidden `.github` folder.
3. Settings > Secrets and variables > Actions: add secret `YT_API_KEY`.
4. Settings > Pages > Source: **GitHub Actions**.
5. Actions tab > Update and deploy > Run workflow.

Edit `channels.txt` to change the list (about 150 channels max on the free quota).

## Notes
- Public subscriber counts are rounded to 3 significant figures.
- History is capped at 30 days. Keeping more, and showing custom ratios, requires accepting
  YouTube's derived metrics amendment: https://developers.google.com/youtube/terms/derived-metrics-policy
- GitHub may run the hourly job late, and can pause schedules on inactive repos.
