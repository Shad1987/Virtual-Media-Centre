# Firebase Project Setup

This repository contains the source code for the Firebase project `liberty-hub3-66644846-10a64`.

## Deployment

To deploy this project to Firebase Hosting:

1. Install Firebase CLI:
   ```bash
   npm install -g firebase-tools
   ```

2. Login to Firebase:
   ```bash
   firebase login
   ```

3. Initialize the project (if not already done):
   ```bash
   firebase init
   ```

4. Deploy:
   ```bash
   firebase deploy
   ```

## Structure

- `firebase.json`: Configuration for Firebase Hosting.
- `.firebaserc`: Project alias configuration.
- `public/`: Directory containing static files to be served.

## Continuous Deployment

This repository includes a GitHub Action to automatically deploy to Firebase Hosting on push.

To enable this:
1. Obtain your Firebase Service Account key (JSON).
2. Add it as a repository secret named `FIREBASE_SERVICE_ACCOUNT_LIBERTY_HUB3_66644846_10A64`.
   - Go to Settings > Secrets and variables > Actions > New repository secret.
3. Push to the `main` branch or any branch starting with `initialize-firebase-project-` to trigger deployment.
