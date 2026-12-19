import {Composition} from 'remotion';
import {Timeline} from './Timeline';
export const Root = () => (
  <Composition id="Timeline" component={Timeline} durationInFrames={180} fps={30} width={1920} height={1080}/>
);
