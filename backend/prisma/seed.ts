import "dotenv/config";
import { PrismaClient } from "@prisma/client";
import * as bcrypt from "bcryptjs";
const prisma=new PrismaClient();
async function main(){
 const email="demo@workbookpdf.local";
 const found=await prisma.user.findUnique({where:{email}});
 if(found){ console.log("Demo workspace already seeded."); return; }
 const org=await prisma.organization.create({data:{name:"WorkbookPDF Demo Workspace"}});
 const user=await prisma.user.create({data:{orgId:org.id,name:"Demo Owner",email,passwordHash:await bcrypt.hash("ChangeMe123!",12),role:"owner"}});
 const delegate=(prisma as any)["workbook"];
 await delegate.createMany({data:[{"title": "Fractions practice pack", "status": "ready", "priority": "normal", "description": "Mathematics \u00b7 Grade 6", "metadata": {}, "orgId": "__ORG_ID__"}, {"title": "Reading comprehension", "status": "draft", "priority": "normal", "description": "English \u00b7 Grade 4", "metadata": {}, "orgId": "__ORG_ID__"}, {"title": "Intro to ecosystems", "status": "published", "priority": "normal", "description": "Science \u00b7 Grade 7", "metadata": {}, "orgId": "__ORG_ID__"}] .map((x:any)=>({...x,orgId:org.id}))});
 const rows=await delegate.findMany({where:{orgId:org.id},select:{id:true,title:true}});
 await prisma.activity.createMany({data:rows.map((row:any)=>({orgId:org.id,recordId:row.id,actorId:user.id,action:"seed.created",details:`Demo record: ${row.title}`}))});
 console.log("Seeded WorkbookPDF. Login: "+email+" / ChangeMe123!");
}
main().catch((e)=>{console.error(e);process.exit(1);}).finally(()=>prisma.$disconnect());
