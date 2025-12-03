import OBSWebSocket from 'obs-websocket-js';
import WebSocket from 'ws';

const obs = new OBSWebSocket();
const wsServerUrl = 'ws://localhost:6677';

async function main() {
  try {
    await obs.connect('ws://192.168.1.15:4455', 'cZPCyfqd4uubbT16', { rpcVersion: 1 });
    console.log('Connected to OBS');

    const ws = new WebSocket(wsServerUrl);

    ws.on('open', () => {
      console.log('Connected to WebSocket server');

      // Repeat every second
      setInterval(async () => {
        try {
          const screenshot = await obs.call('SaveSourceScreenshot', {
            sourceName: 'Game',
            imageFormat: 'jpeg',
            imageCompressionQuality: 100,
            imageFilePath: `/home/peroxidize/Pictures/Screenshots/ocr/processing/screenshot_${Date.now()}.jpeg`,
          });

          console.log(`Screenshot saved successfully at ${new Date().toLocaleTimeString()}`);
        } catch (err) {
          console.error('Error saving screenshot:', err);
        }
      }, 1500); // 1000ms = 1 second
    });

    ws.on('error', (err) => {
      console.error('WebSocket error', err);
    });

  } catch (err) {
    console.error('Error:', err);
  }
}

main();

