import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

// DP table: each cell fills in with a spring, one after another. Timing comes from the frame, not the clock.
const VALUES = [0, 1, 1, 2, 2, 1, 2, 2, 3, 3, 2, 3];
const FONT = "Inter, Arial, sans-serif"; // Inter is used via the house font rule when installed

export const Scene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const titleOpacity = interpolate(frame, [0, 15], [0, 1], { extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ background: "#0b0b12", fontFamily: FONT, color: "#fff" }}>
      <div style={{ position: "absolute", top: 260, width: "100%", textAlign: "center", fontSize: 64, fontWeight: 900, opacity: titleOpacity }}>
        Fewest coins, cell by cell
      </div>
      <div style={{ position: "absolute", top: 600, left: 60, right: 60, display: "flex", flexWrap: "wrap", gap: 18, justifyContent: "center" }}>
        {VALUES.map((v, i) => {
          const start = 20 + i * 12;
          const s = spring({ frame: frame - start, fps, config: { damping: 14 } });
          return (
            <div
              key={i}
              style={{
                width: 150, height: 150, borderRadius: 18, border: "3px solid #3b82f6",
                background: "rgba(59,130,246,0.18)", display: "flex", alignItems: "center", justifyContent: "center",
                fontSize: 72, fontWeight: 900, transform: `scale(${Math.max(0, s)})`,
              }}
            >
              {v}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
