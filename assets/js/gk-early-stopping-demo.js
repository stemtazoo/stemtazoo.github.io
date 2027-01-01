document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-gk-early-stopping-demo]").forEach((demo) => {
    const trainLoss = [0.85, 0.62, 0.48, 0.4, 0.34, 0.29, 0.25, 0.22];
    const valLoss = [0.9, 0.7, 0.55, 0.57, 0.52, 0.53, 0.56, 0.58];
    const minDelta = 0;
    const defaultPatience = 2;

    const buttons = Array.from(demo.querySelectorAll("[data-es-patience]"));
    const resetButton = demo.querySelector("[data-es-reset]");
    const readout = demo.querySelector("[data-es-readout]");
    const note = demo.querySelector("[data-es-note]");
    const trainSolid = demo.querySelector("[data-es-train-solid]");
    const trainDashed = demo.querySelector("[data-es-train-dashed]");
    const valSolid = demo.querySelector("[data-es-val-solid]");
    const valDashed = demo.querySelector("[data-es-val-dashed]");
    const bestPoint = demo.querySelector("[data-es-best-point]");
    const bestLabel = demo.querySelector("[data-es-best-label]");
    const stopPoint = demo.querySelector("[data-es-stop-point]");
    const stopLabel = demo.querySelector("[data-es-stop-label]");
    const svg = demo.querySelector("[data-es-chart]");

    function sx(epoch) {
      return 70 + (epoch - 1) * (530 / 7);
    }
    function sy(value) {
      return 310 - ((value - 0.1) / 0.9) * 270;
    }
    function pathFor(data, fromEpoch, toEpoch) {
      const points = [];
      for (let epoch = fromEpoch; epoch <= toEpoch; epoch += 1) {
        points.push(
          `${epoch === fromEpoch ? "M" : "L"}${sx(epoch).toFixed(1)},${sy(data[epoch - 1]).toFixed(1)}`
        );
      }
      return points.join(" ");
    }

    function simulate(patience) {
      let bestEpoch = 1;
      let bestValue = valLoss[0];
      let wait = 0;
      let stopEpoch = valLoss.length;
      for (let epoch = 2; epoch <= valLoss.length; epoch += 1) {
        const value = valLoss[epoch - 1];
        if (value < bestValue - minDelta) {
          bestValue = value;
          bestEpoch = epoch;
          wait = 0;
        } else {
          wait += 1;
          if (wait >= patience) {
            stopEpoch = epoch;
            break;
          }
        }
      }
      return { bestEpoch, bestValue, stopEpoch };
    }

    function render(patience) {
      const result = simulate(patience);
      const { bestEpoch, bestValue, stopEpoch } = result;

      buttons.forEach((button) => {
        button.setAttribute(
          "aria-pressed",
          String(Number(button.dataset.esPatience) === patience)
        );
      });

      trainSolid.setAttribute("d", pathFor(trainLoss, 1, stopEpoch));
      valSolid.setAttribute("d", pathFor(valLoss, 1, stopEpoch));
      if (stopEpoch < valLoss.length) {
        trainDashed.setAttribute("d", pathFor(trainLoss, stopEpoch, valLoss.length));
        valDashed.setAttribute("d", pathFor(valLoss, stopEpoch, valLoss.length));
        trainDashed.removeAttribute("hidden");
        valDashed.removeAttribute("hidden");
      } else {
        trainDashed.setAttribute("d", "");
        valDashed.setAttribute("d", "");
        trainDashed.setAttribute("hidden", "");
        valDashed.setAttribute("hidden", "");
      }

      bestPoint.setAttribute("cx", sx(bestEpoch).toFixed(1));
      bestPoint.setAttribute("cy", sy(valLoss[bestEpoch - 1]).toFixed(1));
      bestLabel.setAttribute("x", sx(bestEpoch).toFixed(1));
      bestLabel.setAttribute("y", (sy(valLoss[bestEpoch - 1]) + 30).toFixed(1));
      bestLabel.textContent = `最良：${bestEpoch}エポック目`;

      stopPoint.setAttribute("x", (sx(stopEpoch) - 7).toFixed(1));
      stopPoint.setAttribute("y", (sy(valLoss[stopEpoch - 1]) - 7).toFixed(1));
      stopLabel.setAttribute("x", Math.min(sx(stopEpoch), 560).toFixed(1));
      stopLabel.setAttribute("y", (sy(valLoss[stopEpoch - 1]) - 18).toFixed(1));
      stopLabel.textContent = `停止：${stopEpoch}エポック目`;

      svg.setAttribute(
        "aria-label",
        `訓練損失と検証損失の学習曲線。patience=${patience}では、最良は${bestEpoch}エポック目（検証損失${bestValue.toFixed(2)}）、停止は${stopEpoch}エポック目です。停止後の区間は点線です。`
      );

      readout.textContent =
        `patience=${patience}：最良エポック ${bestEpoch}（最良検証損失 ${bestValue.toFixed(2)}）／停止エポック ${stopEpoch}`;

      if (patience === 1) {
        note.textContent =
          "4エポック目の一時的な悪化（0.55→0.57）で即停止するため、5エポック目で0.52まで下がる改善を取り逃がします。最良モデルは3エポック目です。";
      } else if (patience === 2) {
        note.textContent =
          "4エポック目の悪化を1回待つことで、5エポック目の改善（0.52）に到達できます。その後2回改善しなかった7エポック目で停止し、最良モデルは5エポック目です。";
      } else {
        note.textContent =
          "5エポック目の最良（0.52）のあと3回待つため停止は8エポック目まで遅れます。最良モデルは5エポック目のままで、待つ時間を延ばしても必ず良くなるわけではありません。";
      }
    }

    buttons.forEach((button) => {
      button.disabled = false;
      button.addEventListener("click", () => {
        render(Number(button.dataset.esPatience));
      });
    });
    if (resetButton) {
      resetButton.disabled = false;
      resetButton.addEventListener("click", () => {
        render(defaultPatience);
      });
    }

    render(defaultPatience);
  });
});
