import { Composition } from "remotion";
import { Episode, episode } from "./Episode";
import { FPS, HEIGHT, WIDTH } from "./theme";

export const Root: React.FC = () => (
  <Composition id="Episode" component={Episode} durationInFrames={Math.ceil(episode.totalSec * FPS) + FPS} fps={FPS} width={WIDTH} height={HEIGHT} />
);
