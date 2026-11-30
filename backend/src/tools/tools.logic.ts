import { tools } from "./tools.config";
type Input = Record<string, unknown>;
const num=(input:Input,key:string)=>{const value=Number(input[key]);if(!Number.isFinite(value)||value<0)throw new Error(`${key} must be a non-negative number.`);return value;};
const bool=(input:Input,key:string)=>input[key]===true||input[key]==="true"||input[key]===1;
const clamp=(v:number,min:number,max:number)=>Math.min(max,Math.max(min,v));
const round=(v:number,digits=2)=>Number(v.toFixed(digits));
const pct=(a:number,b:number)=>b===0?0:round(a/b*100,1);
const scale=(input:Input,key:string)=>{const v=num(input,key);if(v<1||v>5)throw new Error(`${key} must be between 1 and 5.`);return v;};
export function runDomainTool(key:string,input:Input){
  if(!tools.some(tool=>tool.key===key))throw new Error("Unknown tool.");
  switch(key){
    case "workbook_outline": {
      const subject=String(input.subject??"").trim(); const grade=String(input.gradeLevel??"").trim(); const topic=String(input.topic??"").trim(); const count=Math.round(num(input,"questionCount"));
      if(!subject||!grade||!topic) throw new Error("Subject, grade level, and topic are required.");
      if(count<1||count>60) throw new Error("Question count must be between 1 and 60.");
      const sections=["Warm-up and recall","Guided practice","Independent practice","Challenge question"]; const prompts=Array.from({length:count},(_,i)=>({number:i+1,section:sections[Math.min(3,Math.floor(i/Math.max(1,Math.ceil(count/4))))],prompt:`Create a ${subject} question for ${grade} on ${topic}, item ${i+1}.`}));
      return {title:`${topic}: ${subject} practice`,gradeLevel:grade,questionCount:count,sections,prompts,answerKeyRequired:true};
    }
    default: throw new Error("Tool is not implemented.");
  }
}
