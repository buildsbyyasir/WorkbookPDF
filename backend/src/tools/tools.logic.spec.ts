import { runDomainTool } from "./tools.logic";

describe("WorkbookPDF business logic", () => {
  it("returns a valid result for the demo input", () => {
    const result = runDomainTool("workbook_outline", {subject:"Science",gradeLevel:"Grade 5",topic:"Ecosystems",questionCount:4});
    expect(result).toBeDefined();
  });

  it("rejects invalid input", () => {
    expect(runDomainTool("workbook_outline",{subject:"Science",gradeLevel:"Grade 5",topic:"Ecosystems",questionCount:0})).toThrow();
  });

  it("rejects unknown tool keys", () => {
    expect(() => runDomainTool("unknown_tool", {})).toThrow("Unknown tool.");
  });
});
