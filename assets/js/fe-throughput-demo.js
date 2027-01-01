document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-fe-throughput-demo]").forEach((demo) => {
    const DEFAULT_PARALLEL = 2;
    const DEFAULT_SECONDS = 10;
    let parallel = DEFAULT_PARALLEL;
    let seconds = DEFAULT_SECONDS;
    const parallelButtons = Array.from(demo.querySelectorAll("[data-tp-parallel]"));
    const secondsButtons = Array.from(demo.querySelectorAll("[data-tp-seconds]"));
    const resetButton = demo.querySelector("[data-tp-reset]");
    const readout = demo.querySelector("[data-tp-readout]");
    const note = demo.querySelector("[data-tp-note]");
    const lanes = demo.querySelector("[data-tp-lanes]");
    const segmentLegend = demo.querySelector("[data-tp-segment-legend]");

    function formatPerSecond(value) {
      const rounded = Math.round(value * 1000) / 1000;
      const text = String(rounded);
      return Math.abs(value - rounded) > 1e-9 ? `約${text}` : text;
    }

    function render() {
      const perLane = 60 / seconds;
      const completed = parallel * perLane;
      const perSecond = parallel / seconds;
      const perMinute = perSecond * 60;

      parallelButtons.forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.tpParallel) === parallel)));
      secondsButtons.forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.tpSeconds) === seconds)));

      lanes.textContent = "";
      for (let lane = 1; lane <= parallel; lane += 1) {
        const row = document.createElement("div");
        row.className = "fe-tp-demo__lane";
        const label = document.createElement("span");
        label.className = "fe-tp-demo__lane-label";
        label.textContent = `レーン${lane}`;
        const track = document.createElement("div");
        track.className = "fe-tp-demo__track";
        track.setAttribute("role", "img");
        track.setAttribute("aria-label", `レーン${lane}：1件${seconds}秒の処理を60秒間に${perLane}件完了します`);
        for (let i = 0; i < perLane; i += 1) {
          const segment = document.createElement("span");
          segment.className = "fe-tp-demo__segment";
          segment.setAttribute("aria-hidden", "true");
          const segmentLabel = document.createElement("span");
          segmentLabel.className = "fe-tp-demo__segment-label";
          segmentLabel.textContent = `${seconds}秒`;
          segment.appendChild(segmentLabel);
          track.appendChild(segment);
        }
        row.appendChild(label);
        row.appendChild(track);
        lanes.appendChild(row);
      }

      if (segmentLegend) {
        segmentLegend.textContent = `1ブロック＝${seconds}秒（太い右端が完了時点）`;
      }
      readout.textContent = `同時処理数${parallel}、1件${seconds}秒：60秒間の完了件数 ${completed}件／${formatPerSecond(perSecond)}件/秒／${perMinute}件/分`;
      note.textContent = `この教材では、十分な負荷があり、共有資源の競合やオーバーヘッドがない前提で、1件の処理時間を${seconds}秒で一定としています。そのため同時処理数を増やしても1件の処理時間は短くならず、完了件数が増えるのは複数の処理が並行して進むためです。実際のシステムでは、並列数の変更に伴う競合などで1件の処理時間が変わる場合もあります。`;
    }

    parallelButtons.forEach((b) => {
      b.disabled = false;
      b.addEventListener("click", () => { parallel = Number(b.dataset.tpParallel); render(); });
    });
    secondsButtons.forEach((b) => {
      b.disabled = false;
      b.addEventListener("click", () => { seconds = Number(b.dataset.tpSeconds); render(); });
    });
    if (resetButton) {
      resetButton.disabled = false;
      resetButton.addEventListener("click", () => {
        parallel = DEFAULT_PARALLEL;
        seconds = DEFAULT_SECONDS;
        render();
      });
    }
    render();
  });
});
