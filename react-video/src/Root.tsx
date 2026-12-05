import { Composition } from "remotion";
import { Scene } from "./Scene";

// Vertical 1080x1920, 30 fps. durationInFrames is set to match the narration length (seconds x 30).
export const Root: React.FC = () => (
  <Composition id="Scene" component={Scene} durationInFrames={180} fps={30} width={1080} height={1920} />
);
