import {AbsoluteFill, useCurrentFrame, interpolate, spring, useVideoConfig} from 'remotion';
const events = [
  {y:'1807', t:'Kabakçı İsyanı', s:'III. Selim tahttan indirilir'},
  {y:'1808', t:'Alemdar Baskını', s:'II. Mahmud tahta çıkar'},
  {y:'1826', t:'Vaka-i Hayriye', s:'Yeniçeri Ocağı kaldırılır'},
];
export const Timeline = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const line = interpolate(f, [10, 70], [0, 1400], {extrapolateRight:'clamp'});
  return (
    <AbsoluteFill style={{background:'radial-gradient(circle at 50% 40%, #2a1d14, #0c0806)', fontFamily:'Georgia, serif', color:'#f1e3c6'}}>
      <div style={{position:'absolute', top:120, width:'100%', textAlign:'center', fontSize:72, letterSpacing:4, opacity: interpolate(f,[0,15],[0,1])}}>
        İMPARATORLUĞU SARSAN 20 YIL
      </div>
      <div style={{position:'absolute', top:482, left:260, height:4, width:line, background:'#c9a24a'}}/>
      {events.map((e,i)=>{
        const s = spring({frame: f-40-i*25, fps, config:{damping:14}});
        const x = 260 + i*700;
        return (
          <div key={i} style={{position:'absolute', left:x-150, top:470, width:300, textAlign:'center', opacity:s, transform:`translateY(${(1-s)*40}px)`}}>
            <div style={{width:28, height:28, borderRadius:14, background:'#c9a24a', margin:'0 auto 30px', boxShadow:'0 0 24px #c9a24a'}}/>
            <div style={{fontSize:64, fontWeight:700, color:'#e8c26a'}}>{e.y}</div>
            <div style={{fontSize:40, marginTop:10}}>{e.t}</div>
            <div style={{fontSize:28, marginTop:8, opacity:0.75}}>{e.s}</div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
