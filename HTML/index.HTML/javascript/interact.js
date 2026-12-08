// let value =100;
// console.log(value);
// console.log(typeof value);
// value="hello";
// console.log(typeof value);

// let a=10;
// let b=3;
// //arithematic operators
// console.log(a+b);
// console.log(a-b);
// console.log(a*b);
// console.log(a/b);
// console.log(a%b);
// console.log(a**b);

// //comparison
// console.log(a>b);
// console.log(a<b);
// console.log(a==b);

// //logical
// let isStudent=true;
// let hasID=false;
// console.log(isStudent && hasID);
// console.log(isStudent || hasID);

// //assingment 
// let score=50;
// score+=10;
// console.log(score);

// let age=19;
// if(age>=18){
//     console.log("Eligible");
// }else{
//     console.log("not eligible");
// }

// let marks=85;
// if(marks>=90){
//     console.log("Grade A");
// }else if(marks>=75){
//     console.log("Grade B");
// }else if(marks>=65){
//     console.log("Grade C");
// }else{
//     console.log("fail")
// }

// let day=2;
// switch(day){
//     case 1:
//         console.log("monday");
//         break;
//     case 2:
//         console.log("tuesday");
//         break;
//     case 3:
//         console.log("wednesday");
//         break;
// default:
//     console.log("None");
//     break;
// }

// for(let i=5;i<=5;i++){
//     if(i===3){
//         break;
//     }
//     console.log(i);
// }
// for(let i=5;i<=5;i++){
//     if(i===3){
//         continue;
//     }
//     console.log(i);
// }

// function greet(){
//     console.log("welcome to javascript")
//     }
// greet();
// greet();
// greet();
// function greetStudent(name){
//     console.log("Welcome" + name);
// }
// greetStudent(sahib);
// greetStudent(rahul);

// function add(a,b){
//     return a+b;
// }
// let  result=add(10,20);
// console.log(result)

// const multiply=function(a,b){
//     return a*b;
// };
// console.log(multiply(5,4));

// const subtract=(a,b)=>{
//     return a-b;
// }
// console.log(subtract(10,4));

// let students=["Aman","Raj","Rahul","Ramakant"];
// // console.log(students);
// // console.log(students[1]);
// // console.log(students.lenght);
// // students.push("vikas");
// // // students.unshift("Rahul");
// // // students.shift("Rahul");
// // students.pop();
// // console.log(students);
// // console.log(students.indexOf("Ramakant"));

// let selected=students.slice(1,4);
// console.log(selected);

// let fruits=["apple","mango","banana","papaya"];
// fruits.splice(1,2,"kiwi","grapes");
// console.log(fruits);

// let first=["aman","yug"];
// let second=["rahul","simran"];
// let allstudents=first.concat(second);
// console.log(allstudents);

// let marks=[56,68,99,64];
// // for(let i=0;i<marks.length;i++){
// //     console.log(marks[i]);
// // }

// // marks.forEach(function(marks){
// //     console.log(marks);

// // });

// // let bonus=marks.map(marks=>marks+5);
// // console.log(bonus);
// // console.log(marks);

// let high=marks.filter(marks=>marks>=40);
// console.log(high);
// console.log(marks);

// const students=[{name:"aman",marks:54},{name:"sahib",marks:100}];
// console.log(students[0].name);
// console.log(students[1].name);

// for(let i=1;i<=5;i++){
//     console.log(i);
// }

// let i=1;
// while(i<=5){
//     console.log(i);
//     i++;
// }

// let n=10;

// do{
//     console.log(n);
//     n++;
// }while(n<=5);

// const pattern=/^\d(10)$/;
// console.log(pattern.test("9876543210"));
// console.log(pattern.test("98765"));



document.getElementById("loadUsers").addEventListener("click", async () => {

    const usersList = document.getElementById("users");

    usersList.textContent = "Loading...";

    try {

        const response = await fetch(
            "https://jsonplaceholder.typicode.com/users"
        );

        if (!response.ok) {
            throw new Error("Request failed");
        }

        const users = await response.json();

        usersList.textContent = "";

        users.forEach(user => {
            const li = document.createElement("li");
            li.textContent = user.name + " - " + user.email;
            usersList.appendChild(li);
        });

    } catch (error) {

        usersList.textContent = "Error loading users.";
        console.log(error);
    }
});