import { createSlice } from "@reduxjs/toolkit";

const formSlice = createSlice({
  name: "form",
  initialState: {
    name: "",
    date: "",
    time: "",
    summary: "",
    materials: "",
    importantTopics: ""
  },
  reducers: {
    setForm: (state, action) => {
      return { ...state, ...action.payload };
    },
    clearForm: () => ({
      name: "",
      date: "",
      time: "",
      summary: "",
      materials: "",
      importantTopics: ""
    })
  }
});

export const { setForm, clearForm } = formSlice.actions;
export default formSlice.reducer;
