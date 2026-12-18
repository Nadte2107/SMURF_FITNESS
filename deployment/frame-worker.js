// Encode only the latest sampled frame off the UI thread.
const canvas = new OffscreenCanvas(480, 360);
const context = canvas.getContext('2d');
self.onmessage = async ({data}) => {
  const {bitmap, width, height} = data;
  try {
    canvas.width = width;
    canvas.height = height;
    context.setTransform(-1, 0, 0, 1, width, 0);
    context.drawImage(bitmap, 0, 0, width, height);
    const blob = await canvas.convertToBlob({type:'image/jpeg', quality:.65});
    self.postMessage({blob});
  } catch (error) {
    self.postMessage({error:String(error)});
  } finally {
    bitmap.close();
  }
};
