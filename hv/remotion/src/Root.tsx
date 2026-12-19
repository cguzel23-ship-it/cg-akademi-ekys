import {Composition} from 'remotion';
import {Timeline} from './Timeline';
import {BridgeShort} from './videos/bridge/Bridge';
import {TOTAL} from './videos/bridge/story';
import {Pabuc, DURATION} from './videos/pabuc/Pabuc';
export const Root = () => (<>
  <Composition id="Timeline" component={Timeline} durationInFrames={180} fps={30} width={1920} height={1080}/>
  <Composition id="BridgeShort" component={BridgeShort} durationInFrames={TOTAL} fps={30} width={1080} height={1920}/>
  <Composition id="Pabuc" component={Pabuc} durationInFrames={DURATION} fps={30} width={1080} height={1920}/>
</>);
