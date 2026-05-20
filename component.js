import { Component, Input, OnInit } from '@angular/core';

@Component({
selector: 'foodstore',
templateUrl: './foodstore.html',
styleUrls: ['./foodstore.css']
})

export class ProductListComponent implements OnInit {

@Input() products:any[]=[];

filteredProducts:any[]=[];

showAvailableOnly=false;

ngOnInit(){

this.filteredProducts=this.products;

}

toggleFilter(){

this.showAvailableOnly=!this.showAvailableOnly;

if(this.showAvailableOnly){

this.filteredProducts=
this.products.filter(
product=>product.available
);

}else{

this.filteredProducts=this.products;

}

}

}