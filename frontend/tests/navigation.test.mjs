import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
const source=fs.readFileSync(new URL("../src/components/AppShell.tsx", import.meta.url),"utf8");
const operationsSource=fs.readFileSync(new URL("../src/components/Operations.tsx", import.meta.url),"utf8");
test("operations navigation exposes required modules",()=>{
  for (const item of ["Command Center","Digital Twin","4D Schedule","Progress Review","Change Analysis","Safety","Quality","Risk Forecast","Reports","Cameras","Alerts","Audit Log"]) assert.ok(source.includes(item));
});
test("digital twin exposes explicit empty states",()=>{
  assert.match(operationsSource,/No IFC models are available for this project/);
  assert.match(operationsSource,/This model has no parsed IFC elements/);
  assert.match(operationsSource,/mode==="digital-twin"\)return renderDigitalTwin\(rows,elements\)/);
});
test("report downloads fail visibly instead of saving an API error as a PDF",()=>{
  assert.match(operationsSource,/if\(!response\.ok\)/);
  assert.match(operationsSource,/Download failed/);
  assert.match(operationsSource,/application\/pdf/);
  assert.match(operationsSource,/downloadingReportId/);
});
